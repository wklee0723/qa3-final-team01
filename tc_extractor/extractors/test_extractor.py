"""
테스트 케이스를 추출하는 모듈

주요 개념:
- 데코레이터: @allure.feature, @pytest.mark.parametrize 등
  → 함수 위에 붙여서 추가 정보 제공
- Docstring: 파일/클래스/함수 맨 위의 설명 문자열 (큰따옴표 3개 또는 작은따옴표 3개)
- pytest.mark.parametrize: 하나의 테스트를 여러 데이터로 반복 실행
"""

import ast
import re
from pathlib import Path
from typing import List, Dict, Any, Optional

from .api_analyzer import APIMethodAnalyzer


class TestCaseExtractor:
    """테스트 케이스를 추출하는 메인 클래스 
    
    역할:
    - 테스트 파일(.py)을 읽어서 테스트 케이스 정보 추출
    - @allure 데코레이터에서 메타 정보 가져오기
    - API 호출 정보와 연결
    
    사용 예:
        analyzers = {'board_api': APIMethodAnalyzer('board_api.py')}
        extractor = TestCaseExtractor('test_board.py', analyzers)
        cases = extractor.extract()
    """
    
    def __init__(self, test_file_path: str, api_analyzers: Dict[str, APIMethodAnalyzer]):
        """
        초기화 함수
        
        매개변수:
        - test_file_path: 테스트 파일 경로 (예: 'tests/test_board.py')
        - api_analyzers: API 분석기 딕셔너리
          예: {'board_api': APIMethodAnalyzer 객체}
        
        개념:
        - self.test_cases: 추출한 테스트 케이스들을 담는 리스트
        - self.url_mapping: URL 상수를 실제 URL로 변환하는 딕셔너리
        """
        self.test_file_path = Path(test_file_path)
        self.api_analyzers = api_analyzers
        self.test_cases = []  # 빈 리스트로 시작
        
        # URL 매핑 상수
        self.url_mapping = {
            'BASE_CLASSROOM_URL': 'https://api-classroom.elice.io',
            'BASE_REST_URL': 'https://api-rest.elice.io',
            'BASE_COURSE_URL': 'https://api-course.elice.io',
            'BASE_DASHBOARD_URL': 'https://api-dashboard.elice.io',
            'self.base_url': ''  # API 클래스에서 self.base_url로 정의된 경우
        }
    
    def extract(self) -> List[Dict]:
        """
        테스트 케이스 추출 메인 로직
        
        과정:
        1. 파일 읽기 및 AST 변환
        2. 파일 docstring에서 메타데이터 추출 (대분류, 담당자)
        3. 클래스 찾아서 각 테스트 메서드 분석
        4. 독립 함수로 된 테스트도 분석
        5. parametrize 처리 (여러 케이스로 확장)
        
        반환값:
        - List[Dict]: 테스트 케이스 딕셔너리 리스트
        """
        try:
            # 파일 읽기
            with open(self.test_file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                tree = ast.parse(content)  # AST로 변환
            
            # 파일 메타데이터 추출 (대분류, 담당자)
            file_meta = self._extract_file_metadata(content)
            print(f"      [메타데이터] 대분류: {file_meta.get('대분류')}, 담당자: {file_meta.get('담당자')}")
            
            # 클래스 안의 테스트 메서드 찾기
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    # 클래스의 데코레이터 추출
                    class_decorators = self._extract_decorators(node)
                    print(f"      [클래스 발견] {node.name} - feature: {class_decorators.get('feature')}")
                    
                    # 클래스 안의 각 메서드 확인
                    for item in node.body:
                        # test_로 시작하는 메서드만 처리
                        if isinstance(item, ast.FunctionDef) and item.name.startswith('test_'):
                            print(f"         [테스트 메서드] {item.name}")
                            
                            # 테스트 케이스 정보 추출
                            tc = self._extract_test_case(item, class_decorators, file_meta)
                            
                            if tc:
                                # parametrize 처리 (여러 케이스로 확장)
                                param_cases = self._handle_parametrize(item, tc)
                                if param_cases:
                                    self.test_cases.extend(param_cases)
                                    print(f"            → parametrize로 {len(param_cases)}개 케이스 생성")
                                else:
                                    self.test_cases.append(tc)
                                    print(f"            → 1개 케이스 생성")

            # 독립 함수로 된 테스트 찾기 (클래스 밖의 test_ 함수)
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef) and node.name.startswith('test_'):
                    # 클래스 안에 있는지 확인
                    is_in_class = any(
                        isinstance(parent, ast.ClassDef) 
                        for parent in ast.walk(tree) 
                        if hasattr(parent, 'body') and node in getattr(parent, 'body', [])
                    )
                    
                    # 클래스 밖의 독립 함수만 처리
                    if not is_in_class:
                        print(f"      [독립 함수 발견] {node.name}")
                        tc = self._extract_test_case(node, {}, file_meta)
                        if tc:
                            param_cases = self._handle_parametrize(node, tc)
                            if param_cases:
                                self.test_cases.extend(param_cases)
                                print(f"         → parametrize로 {len(param_cases)}개 케이스 생성")
                            else:
                                self.test_cases.append(tc)
                                print(f"         → 1개 케이스 생성")
            
            return self.test_cases
            
        except Exception as e:
            print(f"      ⚠️  테스트 파일 분석 실패: {e}")
            import traceback
            traceback.print_exc()
            return []
    
    def _convert_severity(self, severity: str) -> str:
        """
        allure.severity 값을 중요도 형식으로 변환
        
        예:
        - 'critical' → 'P0 (Critical)'
        - 'high' → 'P1 (High)'
        
        개념:
        - severity: 테스트 케이스의 중요도
        - P0, P1, P2, P3: Priority 레벨 (숫자가 작을수록 중요)
        """
        severity_lower = severity.lower().strip()
        
        severity_mapping = {
            'critical': 'P0 (Critical)',
            'high': 'P1 (High)',
            'normal': 'P2 (Normal)',
            'low': 'P3 (Low)',
        }
        
        return severity_mapping.get(severity_lower, '')
    
    def _extract_file_metadata(self, content: str) -> Dict:
        """
        파일 docstring에서 메타데이터 추출
        
        찾는 정보:
        - 대분류: 테스트 영역 (예: 게시판, 강의 등)
        - 작성자: 담당자 이름
        
        개념:
        - Docstring: 파일/클래스/함수 맨 위의 큰따옴표 혹은 작은 따옴표 3개로 된 문자열
        - re.search(): 정규식으로 패턴 찾기
        - re.DOTALL: . 패턴이 줄바꿈도 포함하도록 설정
        """
        meta = {'대분류': '', '담당자': ''}
        
        # docstring 찾기
        docstring_match = re.search(r'[\'\"]{3}(.*?)[\'\"]{3}', content, re.DOTALL)
        if docstring_match:
            docstring = docstring_match.group(1)
            
            # 줄 단위로 처리
            for line in docstring.split('\n'):
                line = line.strip()  # 앞뒤 공백 제거
                
                # 대분류 찾기
                if line.startswith('대분류'):
                    if ':' in line:
                        # "대분류 : 값" 또는 "대분류: 값"을 콜론 기준으로 분리
                        parts = line.split(':', 1)  # 최대 2개로 분리
                        if len(parts) == 2:
                            value = parts[1].strip()
                            if value:  # 빈 문자열이 아닐 때만
                                meta['대분류'] = value
                
                # 작성자 찾기
                elif line.startswith('작성자'):
                    if ':' in line:
                        parts = line.split(':', 1)
                        if len(parts) == 2:
                            value = parts[1].strip()
                            if value:
                                meta['담당자'] = value
        
        return meta
    
    def _extract_decorators(self, node) -> Dict:
        """
        데코레이터에서 정보 추출
        
        예:
        @allure.feature("게시판")
        @allure.story("목록 조회")
        
        → {'feature': '게시판', 'story': '목록 조회'}
        
        개념:
        - 데코레이터: @로 시작하는 함수 위의 표시
        - ast.Call: 함수 호출 (예: feature("게시판"))
        - ast.Attribute: 속성 접근 (예: allure.feature)
        """
        decorators = {}
        
        for dec in node.decorator_list:
            # 함수 호출 형태의 데코레이터
            if isinstance(dec, ast.Call):
                if hasattr(dec.func, 'attr'):
                    dec_name = dec.func.attr  # 예: 'feature', 'story'
                    
                    # 첫 번째 인자 가져오기
                    if dec.args:
                        first_arg = dec.args[0]
                        
                        # 문자열 상수
                        if isinstance(first_arg, ast.Constant):
                            decorators[dec_name] = first_arg.value
                        
                        # 속성 (예: allure.severity.CRITICAL)
                        elif isinstance(first_arg, ast.Attribute):
                            decorators[dec_name] = first_arg.attr
        
        return decorators
    
    def _resolve_url(self, url_const: str) -> str:
        """
        URL 상수를 실제 URL로 치환
        
        예:
        - 'BASE_CLASSROOM_URL' → 'https://api-classroom.elice.io'
        - 'https://api-rest.elice.io/...' → 그대로 사용 (이미 전체 URL)
        
        개념:
        - startswith('http'): URL인지 확인
        - 이미 전체 URL이면 매핑 필요 없음
        """
        
        # 이미 http로 시작하면 전체 URL이므로 그대로 반환
        if url_const.startswith('http'):
            return url_const
        
        # 아니면 매핑 테이블에서 찾기
        return self.url_mapping.get(url_const, url_const)
    
    def _extract_test_case(self, func_node, class_decs: Dict, file_meta: Dict) -> Dict:
        """
        개별 테스트 케이스 정보 추출
        
        추출하는 정보:
        - NO: 테스트 케이스 ID
        - 대분류/중분류: 테스트 영역
        - 기능: 테스트 대상 기능
        - 테스트 시나리오: 구체적인 테스트 내용
        - Method, URL: API 정보
        - 기대결과: assert 문에서 추출
        
        개념:
        - class_decs: 클래스의 데코레이터 (상위 레벨)
        - func_decs: 함수의 데코레이터 (현재 레벨)
        - 우선순위: 함수 > 클래스 (더 구체적인 것 우선)
        """
        # 기본 테스트 케이스 구조
        tc = {
            'NO': '',
            '대분류': file_meta.get('대분류', ''),
            '중분류': '',
            '기능': '',
            '테스트 시나리오': '',
            'Method': '',
            'URL': '',
            'URL(Path)': '',
            'Query Params': '',
            'Request Body': '',
            'Headers': '',
            '기대결과': '',
            '담당자': file_meta.get('담당자', ''),
            '실제결과': '',
            'Response(Header)': '',
            'Response(Body)': '',
            '결과 상태': ''  # 기본값 (나중에 실제 결과로 업데이트)
        }
        
        # 메서드의 데코레이터 추출
        func_decs = self._extract_decorators(func_node)
        
        # 중분류(feature) 추출: 클래스 우선 → 메서드 fallback
        if 'feature' in class_decs:
            tc['중분류'] = class_decs['feature']
            print(f"            [중분류] 클래스에서: '{class_decs['feature']}'")
        elif 'feature' in func_decs:
            tc['중분류'] = func_decs['feature']
            print(f"            [중분류] 메서드에서: '{func_decs['feature']}'")
        else:
            tc['중분류'] = ''
            print(f"            [중분류] ⚠️ 없음")
        
        # ID 추출 (@allure.id("TC-01, TC-02"))
        if 'id' in func_decs:
            id_value = func_decs['id']
            id_list = [id.strip() for id in id_value.split(',')]
            tc['NO'] = id_list[0]  # 첫 번째 ID 사용
            tc['_all_ids'] = id_list  # 전체 ID 임시 저장 (parametrize용)
        
        # 기능 추출 (story에서 괄호/하이픈 뒤 제거)
        # 예: "강의 목록 조회 (정상)" → "강의 목록 조회"
        if 'story' in func_decs:
            story = func_decs['story']
            tc['기능'] = re.sub(r'\s*[\(\-].*', '', story).strip()
        else:
            tc['기능'] = ''
        
        # 테스트 시나리오 우선순위: description > title > story
        if 'description' in func_decs:
            tc['테스트 시나리오'] = func_decs['description']
        elif 'title' in func_decs:
            tc['테스트 시나리오'] = func_decs['title']
        elif 'story' in func_decs:
            tc['테스트 시나리오'] = func_decs['story']
        
        # 시나리오가 없으면 함수명으로 생성
        # 예: test_get_board_list → Get Board List
        if not tc['테스트 시나리오']:
            tc['테스트 시나리오'] = func_node.name.replace('test_', '').replace('_', ' ').title()
        
        # API 호출 정보 추출
        api_method_name = self._find_api_method_call(func_node)
        print(f"            [API 호출] {api_method_name}")
        
        if api_method_name:
            api_info = self._get_api_info(api_method_name)
            if api_info:
                print(f"            [API 정보 찾음!] {api_info['method']} {api_info['base_url']}{api_info['path'][:30]}")
                
                # API 정보를 테스트 케이스에 추가
                tc['Method'] = api_info['method']
                tc['URL'] = self._resolve_url(api_info['base_url'])
                tc['URL(Path)'] = api_info['path']
                
                # Query Parameters
                if api_info['params']:
                    tc['Query Params'] = '\n'.join(api_info['params'])
                    print(f"               Params: {', '.join(api_info['params'])}")
                
                # Request Body
                if api_info['data_fields']:
                    tc['Request Body'] = '\n'.join(api_info['data_fields'])
                    print(f"               Body: {', '.join(api_info['data_fields'])}")
                
                # Headers
                if api_info['headers']:
                    tc['Headers'] = '\n'.join(api_info['headers'])
                    print(f"               Headers: {', '.join(api_info['headers'])}")
                
                # 기능이 비어있으면 API 메서드명으로 채우기
                if not tc['기능']:
                    tc['기능'] = api_method_name.replace('get_', '').replace('post_', '').replace('_', ' ').title()
            else:
                print(f"            [API 정보 없음!] '{api_method_name}' 메서드를 API 파일에서 찾을 수 없음")
        else:
            print(f"            [API 호출 없음] 테스트 코드에서 API 호출을 찾지 못함")
        
        # 기대결과 추출 (assert 문에서)
        tc['기대결과'] = self._extract_assertions(func_node)
        
        # 임시 데이터 제거
        tc.pop('_all_ids', None)
        return tc
    
    def _find_api_method_call(self, func_node) -> Optional[str]:
        """
        함수 본문에서 API 메서드 호출 찾기
        
        찾는 패턴:
        - api.get_board_list()
        - board_api.create_post()
        
        개념:
        - ast.Call: 함수 호출
        - ast.Attribute: 속성 접근 (예: api.get_board)
        - ast.Name: 변수 이름
        """
        for node in ast.walk(func_node):
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Attribute):
                    method_name = node.func.attr  # 메서드 이름
                    
                    if isinstance(node.func.value, ast.Name):
                        obj_name = node.func.value.id  # 객체 이름
                        
                        # 'api'가 포함된 객체인지 확인
                        if 'api' in obj_name.lower():
                            # private 메서드(_로 시작) 제외
                            if not method_name.startswith('_'):
                                print(f"               찾은 API 호출: {obj_name}.{method_name}()")
                                return method_name
        return None
    
    def _get_api_info(self, method_name: str) -> Optional[Dict]:
        """
        모든 API 분석기에서 메서드 정보 검색
        
        과정:
        1. 각 API 분석기에 메서드가 있는지 확인
        2. 찾으면 해당 정보 반환
        3. 못 찾으면 None 반환
        """
        for api_name, analyzer in self.api_analyzers.items():
            info = analyzer.get_method_info(method_name)
            if info:
                print(f"               매칭됨: {api_name} 파일에서 '{method_name}' 발견")
                return info
        
        # 못 찾았을 때: 사용 가능한 메서드 목록 출력
        print(f"               사용 가능한 API 메서드:")
        for api_name, analyzer in self.api_analyzers.items():
            if analyzer.methods:
                methods = list(analyzer.methods.keys())[:3]  # 처음 3개만
                print(f"                  - {api_name}: {', '.join(methods)}...")
        
        return None
    
    def _extract_assertions(self, func_node) -> str:
        """
        assert 문에서 기대결과 추출
        
        찾는 패턴:
        - assert response.status_code == 200
        - assert "id" in response.json()
        - assert isinstance(data, list)
        
        개념:
        - ast.Assert: assert 문
        - ast.unparse(): AST를 다시 코드로 변환
        """
        assertions = []
        
        for node in ast.walk(func_node):
            if isinstance(node, ast.Assert):
                try:
                    # assert 문을 문자열로 변환
                    assertion_text = ast.unparse(node.test)
                    
                    # 상태 코드 검증
                    if 'status_code' in assertion_text:
                        if '200' in assertion_text:
                            assertions.insert(0, 'HTTP 200 OK 응답')
                        elif '201' in assertion_text:
                            assertions.insert(0, 'HTTP 201 Created')
                        elif '409' in assertion_text:
                            assertions.insert(0, 'HTTP 409 Conflict')
                        elif '422' in assertion_text:
                            assertions.insert(0, 'HTTP 422 Unprocessable')
                        elif '404' in assertion_text:
                            assertions.insert(0, 'HTTP 404 Not Found')
                        else:
                            assertions.append(f'상태 코드 검증')
                    
                    # status = "ok" 검증
                    elif 'status' in assertion_text and 'ok' in assertion_text:
                        assertions.append('응답 status = "ok"')
                    
                    # 필드 존재 검증 (예: "id" in response)
                    elif ' in ' in assertion_text:
                        field_match = re.search(r'"([^"]+)"\s+in', assertion_text)
                        if field_match:
                            assertions.append(f"'{field_match.group(1)}' 필드 존재")
                    
                    # 타입 검증
                    elif 'isinstance' in assertion_text:
                        assertions.append('데이터 타입 검증')
                    
                    # 길이/범위 검증
                    elif 'len(' in assertion_text or '<=' in assertion_text or '>=' in assertion_text:
                        assertions.append('데이터 범위/개수 검증')
                    
                except:
                    pass
        
        # 중복 제거 (순서 유지)
        unique = []
        seen = set()
        for a in assertions:
            if a not in seen:
                unique.append(a)
                seen.add(a)
                if len(unique) >= 5:  # 최대 5개
                    break
        
        # 줄바꿈으로 연결
        return '\n'.join(unique) if unique else '응답 검증'
    
    def _handle_parametrize(self, func_node, base_tc: Dict) -> Optional[List[Dict]]:
        """
        @pytest.mark.parametrize 처리
        
        예:
        @pytest.mark.parametrize("tc_id, data", [
            ("TC001", {"name": "테스트1"}),
            ("TC002", {"name": "테스트2"}),
        ])
        → 2개의 테스트 케이스로 확장
        
        개념:
        - parametrize: 하나의 테스트를 여러 데이터로 반복 실행
        - tc_id: 각 케이스의 고유 ID
        """
        for decorator in func_node.decorator_list:
            if isinstance(decorator, ast.Call):
                # parametrize 데코레이터 찾기
                if (hasattr(decorator.func, 'attr') and 
                    decorator.func.attr == 'parametrize'):
                    
                    param_names = None
                    param_data = []
                    
                    # 파라미터 이름 추출 (예: "tc_id, data")
                    if decorator.args and isinstance(decorator.args[0], ast.Constant):
                        param_names = decorator.args[0].value
                    
                    # 파라미터 데이터 추출
                    if len(decorator.args) > 1 and isinstance(decorator.args[1], ast.List):
                        for item in decorator.args[1].elts:
                            if isinstance(item, ast.Tuple):
                                param_data.append(item.elts)
                    
                    # tc_id가 있는지 확인
                    has_tc_id = param_names and 'tc_id' in param_names
                    
                    # tc_id가 있으면 각 데이터로 케이스 생성
                    if has_tc_id and param_data:
                        cases = []
                        for data_tuple in param_data:
                            tc_copy = base_tc.copy()
                            
                            # 마지막 값이 tc_id (예: "TC001")
                            if data_tuple and isinstance(data_tuple[-1], ast.Constant):
                                tc_id = data_tuple[-1].value
                                tc_copy['NO'] = tc_id
                                if tc_id not in tc_copy['테스트 시나리오']:
                                    tc_copy['테스트 시나리오'] += f" ({tc_id})"
                            
                            tc_copy.pop('_all_ids', None)
                            cases.append(tc_copy)
                        
                        return cases
                    
                    # _all_ids가 있으면 그것으로 케이스 생성
                    if '_all_ids' in base_tc and len(base_tc['_all_ids']) > 1:
                        param_count = len(param_data) if param_data else 0
                        all_ids = base_tc['_all_ids']
                        
                        if len(all_ids) == param_count:
                            cases = []
                            for tc_id in all_ids:
                                tc_copy = base_tc.copy()
                                tc_copy['NO'] = tc_id
                                tc_copy.pop('_all_ids', None)
                                cases.append(tc_copy)
                            return cases
                    
                    # ids 키워드 인자 확인
                    ids_list = None
                    for keyword in decorator.keywords:
                        if keyword.arg == 'ids':
                            if isinstance(keyword.value, ast.List):
                                ids_list = [
                                    e.value for e in keyword.value.elts 
                                    if isinstance(e, ast.Constant)
                                ]
                    
                    # ids로 케이스 생성
                    if ids_list:
                        cases = []
                        for idx, test_id in enumerate(ids_list, 1):
                            tc_copy = base_tc.copy()
                            tc_copy['테스트 시나리오'] += f" - {test_id}"
                            tc_copy.pop('_all_ids', None)
                            cases.append(tc_copy)
                        return cases
        
        return None