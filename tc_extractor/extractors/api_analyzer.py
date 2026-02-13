"""
API 메서드 정보를 분석하는 모듈

주요 개념:
- AST (Abstract Syntax Tree): 파이썬 코드를 트리 구조로 변환
  → 코드를 실행하지 않고도 구조를 분석할 수 있음
- ast.parse(): 코드 문자열을 AST로 변환
- ast.walk(): AST의 모든 노드를 순회
"""

import ast
from pathlib import Path
from typing import Dict, Optional


class APIMethodAnalyzer:
    """API 메서드 정보를 분석하는 클래스 
    
    역할:
    - API 파일(.py)을 읽어서 각 메서드의 HTTP 정보 추출
    - HTTP Method (GET, POST 등), URL, Parameters 등 분석
    
    사용 예:
        analyzer = APIMethodAnalyzer('board_api.py')
        info = analyzer.get_method_info('get_board_list')
        print(info['method'])  # 'GET'
        print(info['path'])    # '/api/boards'
    """
    
    def __init__(self, api_file_path: str):
        """
        초기화 함수
        
        개념:
        - Path: 파일 경로를 다루는 객체 (문자열보다 편리함)
        - self.methods: 딕셔너리로 메서드 정보 저장
          예: {'get_board_list': {'method': 'GET', 'path': '/boards'}}
        - self.class_base_url: API 클래스의 base_url 속성값 저장
        """
        self.api_file_path = Path(api_file_path)
        self.methods = {}  # 빈 딕셔너리로 시작
        self.class_base_url = ''  # 클래스의 base_url 저장 (김나라님 패턴 지원)
        
        # 파일이 존재하면 분석 시작
        if self.api_file_path.exists():
            self._analyze()
    
    def _analyze(self):
        """
        API 파일 전체 분석
        
        과정:
        1. 파일을 읽어서 AST로 변환
        2. 모든 클래스 찾기
        3. __init__ 메서드에서 self.base_url 추출 (김나라님 패턴)
        4. 클래스 안의 메서드들 분석
        5. self.methods에 저장
        
        개념:
        - ast.ClassDef: 클래스 정의 노드
        - ast.FunctionDef: 함수 정의 노드
        - startswith('_'): 언더스코어로 시작하는 private 메서드 제외
        """
        print(f"      [디버그] API 파일 분석 시작: {self.api_file_path}")
        try:
            # 파일 읽기 (UTF-8 인코딩)
            with open(self.api_file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                print(f"      [디버그] 파일 읽기 성공, 크기: {len(content)} bytes")
                tree = ast.parse(content)  # 코드를 AST로 변환
                print(f"      [디버그] AST 파싱 성공")
            
            # AST의 모든 노드를 순회
            class_count = 0
            for node in ast.walk(tree):
                # 클래스를 찾으면
                if isinstance(node, ast.ClassDef):
                    class_count += 1
                    print(f"      [디버그] 클래스 발견: {node.name}")
                    # 1단계: __init__ 에서 self.base_url 추출
                    for item in node.body:
                        if isinstance(item, ast.FunctionDef) and item.name == '__init__':
                            self._extract_base_url_from_init(item)
                    
                    # 2단계: 클래스 안의 모든 메서드 확인
                    method_count = 0
                    for method in node.body:
                        # 함수이고, private 메서드가 아니면
                        if isinstance(method, ast.FunctionDef) and not method.name.startswith('_'):
                            method_count += 1
                            # 메서드 정보 추출
                            info = self._extract_method_info(method, content)
                            # 딕셔너리에 저장 (메서드명이 key)
                            self.methods[method.name] = info
                            print(f"      [API 메서드 발견] {method.name} → {info['method']} {info['path'][:50] if info['path'] else '(경로 없음)'}")
                    print(f"      [디버그] {node.name} 클래스에서 {method_count}개 메서드 추출")
            
            print(f"      [디버그] 총 {class_count}개 클래스 분석 완료")
            print(f"      [디버그] 추출된 메서드 목록: {list(self.methods.keys())}")
        except Exception as e:
            print(f"      ⚠️  API 파일 분석 실패: {e}")
            import traceback
            traceback.print_exc()
    
    def _extract_base_url_from_init(self, init_node):
        """
        __init__ 메서드에서 self.base_url 값 추출
        
        찾는 패턴:
        - self.base_url = "https://api-rest.elice.io/org/qatrack/board"
        
        개념:
        - ast.Assign: 변수 할당
        - ast.Attribute: 속성 접근 (self.base_url)
        - ast.Constant: 상수 값
        """
        for node in ast.walk(init_node):
            if isinstance(node, ast.Assign):
                # 할당 대상이 self.base_url인지 확인
                for target in node.targets:
                    if isinstance(target, ast.Attribute):
                        # self.base_url 패턴
                        if (isinstance(target.value, ast.Name) and 
                            target.value.id == 'self' and 
                            'base' in target.attr.lower() and 
                            'url' in target.attr.lower()):
                            
                            # 값 추출
                            if isinstance(node.value, ast.Constant):
                                self.class_base_url = node.value.value
                                print(f"      [클래스 base_url 발견] {self.class_base_url}")
    
    def _extract_method_info(self, func_node, file_content: str) -> Dict:
        """
        개별 메서드에서 HTTP 정보 추출
        
        찾는 정보:
        - endpoint: API 경로 (/boards, /posts 등)
        - url: 전체 URL
        - params: Query Parameters (URL 뒤의 ?key=value)
        - headers: HTTP 헤더 (Authorization, Content-Type 등)
        - data: Request Body (POST 요청 시 전송 데이터)
        
        개념:
        - ast.Assign: 변수 할당 (예: endpoint = "/boards")
        - ast.Name: 변수 이름
        - ast.Dict: 딕셔너리 (예: {'key': 'value'})
        - ast.Return: return 문
        
        개선사항:
        - self.base_url 패턴도 인식 (김나라님 코드 지원)
        """
        # 기본 정보 구조 (딕셔너리)
        info = {
            'method': 'GET',          # HTTP 메서드 (기본값: GET)
            'base_url': '',           # 기본 URL
            'path': '',               # API 경로
            'full_url': '',           # 전체 URL
            'params': [],             # Query Parameters 리스트
            'headers': [],            # Headers 리스트
            'data_fields': []         # Request Body 필드 리스트
        }
        
        endpoint_path = None
    
        # 메서드 안의 모든 노드 순회
        for node in ast.walk(func_node):
            # 1. endpoint 변수 찾기
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    # endpoint = "..." 형태 찾기
                    if isinstance(target, ast.Name) and target.id == 'endpoint':
                        endpoint_path = self._extract_path_from_node(node.value)
                        print(f"         [endpoint 발견] {endpoint_path}")
            
            # 2. url 변수 찾기
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name) and target.id == 'url':
                        url_info = self._parse_url(node.value)
                        info.update(url_info)  # info 딕셔너리 업데이트
            
            # 3. params 딕셔너리 찾기
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name) and target.id == 'params':
                        # 딕셔너리면 key들 추출
                        if isinstance(node.value, ast.Dict):
                            for key in node.value.keys:
                                if isinstance(key, ast.Constant):
                                    info['params'].append(key.value)
            
            # 4. headers 딕셔너리 찾기
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name) and target.id == 'headers':
                        if isinstance(node.value, ast.Dict):
                            for key in node.value.keys:
                                if isinstance(key, ast.Constant):
                                    info['headers'].append(key.value)
            
            # 5. data/payload/files 딕셔너리 찾기
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name) and target.id in ['data', 'payload', 'files']:
                        if isinstance(node.value, ast.Dict):
                            for key in node.value.keys:
                                if isinstance(key, ast.Constant):
                                    info['data_fields'].append(key.value)
            
            # 6. return 문에서 HTTP 메서드 찾기
            # 예: return self.get(...) → GET
            #     return self.post(...) → POST
            if isinstance(node, ast.Return):
                if isinstance(node.value, ast.Call):
                    if isinstance(node.value.func, ast.Attribute):
                        method_name = node.value.func.attr
                        info['method'] = method_name.upper()
        
        # endpoint를 path에 치환
        # 예: url = f"{BASE_URL}{endpoint}" 형태를 실제 경로로 변환
        if endpoint_path and '{ENDPOINT_PLACEHOLDER}' in info.get('path', ''):
            info['path'] = info['path'].replace('{ENDPOINT_PLACEHOLDER}', endpoint_path)
            print(f"         [path 치환 완료] {info['path']}")
        
        # self.base_url 패턴일 때 클래스의 base_url 사용
        if info['base_url'] == 'self.base_url' and self.class_base_url:
            # path에서 {self.base_url} 부분을 제거하고 실제 경로만 남김
            if '{self.base_url}' in info['path']:
                info['path'] = info['path'].replace('{self.base_url}', '')
                print(f"         [self.base_url 치환] {self.class_base_url} + {info['path']}")
            
            # full_url도 업데이트
            info['full_url'] = self.class_base_url + info['path']
            info['base_url'] = self.class_base_url
        
        return info
    
    def _parse_url(self, url_node) -> Dict:
        """
        URL AST 노드에서 정보 추출
        
        처리하는 형태:
        1. f-string: f"{BASE_URL}/boards"
        2. f-string with self: f"{self.base_url}/article/list/"  ← 김나라님 패턴
        3. 일반 문자열: "https://api.example.com/boards"
        
        개념:
        - ast.JoinedStr: f-string 표현 (예: f"hello {name}")
        - ast.FormattedValue: f-string 안의 변수 부분 ({name})
        - ast.Attribute: 속성 접근 (예: self.base_url)
        - ast.Constant: 상수 값 ("hello")
        """
        result = {'base_url': '', 'path': '', 'full_url': ''}
        
        # f-string인 경우
        if isinstance(url_node, ast.JoinedStr):
            parts = []  # URL 조각들
            base_found = False
            
            # f-string의 각 부분 순회
            for val in url_node.values:
                # 문자열 부분
                if isinstance(val, ast.Constant):
                    parts.append(val.value)
                
                # 변수 부분 (예: {BASE_URL} 또는 {self.base_url})
                elif isinstance(val, ast.FormattedValue):
                    # ✨ 개선: self.base_url 패턴 인식
                    if isinstance(val.value, ast.Attribute):
                        # self.base_url 같은 속성 접근
                        attr_name = val.value.attr
                        if 'base' in attr_name.lower() and 'url' in attr_name.lower():
                            result['base_url'] = 'self.base_url'
                            base_found = True
                            parts.append('{self.base_url}')
                        else:
                            parts.append(f'{{self.{attr_name}}}')
                    
                    # 일반 변수 (예: {BASE_URL})
                    elif isinstance(val.value, ast.Name):
                        var_name = val.value.id
                        
                        # BASE_URL 같은 상수 발견
                        if 'BASE' in var_name and 'URL' in var_name:
                            result['base_url'] = var_name
                            base_found = True
                            parts.append(f'{{{var_name}}}')
                        
                        # endpoint 변수
                        elif var_name == 'endpoint':
                            parts.append('{ENDPOINT_PLACEHOLDER}')
                        
                        # 기타 변수
                        else:
                            parts.append(f'{{{var_name}}}')
                    else:
                        parts.append('{...}')
            
            # 전체 URL 조합
            full_url = ''.join(parts)
            result['full_url'] = full_url
            
            # path 추출 (BASE_URL 제외한 나머지)
            if base_found and len(parts) > 1:
                path_parts = [p for p in parts if not ('BASE' in str(p) and 'URL' in str(p))]
                result['path'] = ''.join(path_parts)
            else:
                result['path'] = full_url
        
        # 일반 문자열인 경우
        elif isinstance(url_node, ast.Constant):
            result['full_url'] = url_node.value
            result['path'] = url_node.value
        
        return result
    
    def _extract_path_from_node(self, node) -> str:
        """
        AST 노드에서 경로 문자열 추출 (f-string 포함)
        
        예:
        - "/boards" → "/boards"
        - f"/boards/{board_id}" → "/boards/{board_id}"
        """
        # 일반 문자열
        if isinstance(node, ast.Constant):
            return node.value
        
        # f-string
        elif isinstance(node, ast.JoinedStr):
            parts = []
            for val in node.values:
                if isinstance(val, ast.Constant):
                    parts.append(val.value)
                elif isinstance(val, ast.FormattedValue):
                    if isinstance(val.value, ast.Name):
                        var_name = val.value.id
                        parts.append(f'{{{var_name}}}')
                    else:
                        parts.append('{...}')
            return ''.join(parts)
        
        return ''
    
    def get_method_info(self, method_name: str) -> Optional[Dict]:
        """
        메서드 이름으로 정보 조회
        
        사용 예:
            info = analyzer.get_method_info('get_board_list')
            if info:
                print(info['method'])  # 'GET'
        
        반환값:
        - 찾으면: 딕셔너리 (메서드 정보)
        - 못 찾으면: None
        """
        return self.methods.get(method_name)