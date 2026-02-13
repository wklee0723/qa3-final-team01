"""
테스트 케이스 자동 추출 메인 실행 파일

개선 사항:
1. 파일 분리로 가독성 향상
2. 함수 단위로 역할 분리
3. 재사용 가능한 모듈 구조

개념:
- import: 다른 파일의 코드 가져오기
- from ... import: 특정 클래스/함수만 가져오기
- 모듈화: 코드를 여러 파일로 나눠서 관리
"""

from pathlib import Path

# 우리가 만든 모듈들 import
from extractors import APIMethodAnalyzer, TestCaseExtractor, ExcelWriter
from tc_config import (
    TESTS_FOLDER, 
    APIS_FOLDER, 
    OUTPUT_DIR, 
    BASE_FILENAME,
    TEST_TO_API_MAPPING
)


def main():
    """
    메인 실행 함수
    
    과정:
    1. 출력 파일명 결정 (버전 관리)
    2. API 파일들 분석
    3. 테스트 파일들에서 케이스 추출
    4. 엑셀 파일 생성
    5. 통계 출력
    
    개념:
    - main(): 프로그램의 시작점
    - 각 단계를 별도 함수로 분리하여 가독성 향상
    """
    print("=" * 80)
    print("🚀 테스트 케이스 자동 추출 (개선 버전)")
    print("=" * 80)
    
    # 1단계: 출력 파일명 결정
    output_file = _get_output_filename()
    print(f"\n📝 저장할 파일명: {output_file.name}")
    
    # 2단계: API 파일 분석
    api_analyzers = _analyze_api_files()
    
    # 3단계: 테스트 파일 분석
    all_test_cases = _extract_test_cases(api_analyzers)
    
    # 4단계: 엑셀 파일 생성
    _create_excel(all_test_cases, output_file)
    
    # 5단계: 통계 출력
    _print_statistics(all_test_cases)
    
    print("\n" + "=" * 80)
    print("✅ 완료!")
    print("=" * 80)


def _get_output_filename() -> Path:
    """
    버전 번호가 붙은 출력 파일명 생성
    
    동작:
    - test_cases_v1.xlsx가 있으면 v2 생성
    - test_cases_v2.xlsx가 있으면 v3 생성
    - 중복되지 않는 파일명 찾기
    
    개념:
    - mkdir(parents=True): 상위 폴더도 함께 생성
    - exist_ok=True: 폴더가 이미 있어도 에러 안 남
    - while True: 조건이 맞을 때까지 반복
    """
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    version = 1
    while True:
        output_file = OUTPUT_DIR / f'{BASE_FILENAME}_v{version}.xlsx'
        # 파일이 없으면 (중복 아니면) 반환
        if not output_file.exists():
            return output_file
        version += 1  # 있으면 버전 증가


def _analyze_api_files() -> dict:
    """
    API 파일들을 분석하여 분석기 딕셔너리 반환
    
    과정:
    1. APIS_FOLDER에서 *api.py 파일 찾기
    2. 각 파일마다 APIMethodAnalyzer 생성
    3. 딕셔너리로 반환 (파일명: 분석기 객체)
    
    개념:
    - glob('*api.py'): 파일명 패턴으로 파일 찾기
    - list(): 제너레이터를 리스트로 변환
    - .stem: 파일명에서 확장자 제거 (board_api.py → board_api)
    """
    print("\n📂 API 파일 분석 중...")
    api_files = list(APIS_FOLDER.glob('*api.py'))
    api_analyzers = {}
    
    for api_file in api_files:
        print(f"\n   🔍 {api_file.name}")
        analyzer = APIMethodAnalyzer(api_file)
        api_analyzers[api_file.stem] = analyzer
    
    print(f"\n   ✅ 총 {len(api_analyzers)}개 API 파일 분석 완료")
    print(f"   📋 분석된 API 파일들: {', '.join(api_analyzers.keys())}")
    
    return api_analyzers


def _extract_test_cases(api_analyzers: dict) -> list:
    """
    테스트 파일들에서 테스트 케이스 추출
    
    과정:
    1. TESTS_FOLDER에서 테스트 파일 찾기
    2. 각 파일마다 사용할 API 매핑
    3. TestCaseExtractor로 케이스 추출
    4. 모든 케이스 합치기
    
    개념:
    - 리스트 컴프리헨션: [조건에 맞는 항목들]
    - extend(): 리스트에 다른 리스트 추가
    """
    print("\n" + "=" * 80)
    print("📝 테스트 파일 분석 중...")
    print("=" * 80)
    
    # 테스트 파일 찾기 (test가 포함되고, api.py는 제외)
    test_files = [
        f for f in TESTS_FOLDER.glob('*test*.py') 
        if 'test' in f.name and not f.name.endswith('_api.py')
    ]
    all_test_cases = []
    
    for test_file in test_files:
        print(f"\n   📄 {test_file.name}")
        
        # API 매핑 찾기
        matched_apis = _match_apis(test_file.stem, api_analyzers)
        if not matched_apis:
            print(f"      ❌ 사용할 API 분석기가 없습니다!")
            continue
        
        # 테스트 케이스 추출
        extractor = TestCaseExtractor(test_file, matched_apis)
        cases = extractor.extract()
        all_test_cases.extend(cases)
        print(f"\n      ✅ {len(cases)}개 테스트 케이스 추출 완료")
    
    print("\n" + "=" * 80)
    print(f"   총 {len(all_test_cases)}개 테스트 케이스 추출 완료!")
    print("=" * 80)
    
    return all_test_cases


def _match_apis(test_stem: str, api_analyzers: dict) -> dict:
    """
    테스트 파일에 맞는 API 분석기 찾기
    
    동작:
    - TEST_TO_API_MAPPING에 있으면: 해당 API만 사용
    - 없으면: 모든 API 사용
    
    개념:
    - 딕셔너리 조회: mapping.get(key, default)
    - {} vs api_analyzers: 빈 딕셔너리 vs 전체
    """
    matched_apis = {}
    
    # 매핑 테이블에서 찾기
    if test_stem in TEST_TO_API_MAPPING:
        print(f"      ✅ 매핑 발견: {TEST_TO_API_MAPPING[test_stem]}")
        
        for api_name in TEST_TO_API_MAPPING[test_stem]:
            if api_name in api_analyzers:
                matched_apis[api_name] = api_analyzers[api_name]
                print(f"         연결됨: {api_name}")
            else:
                print(f"         ⚠️  '{api_name}' API 파일을 찾을 수 없음")
    else:
        # 매핑 없으면 전체 API 사용
        print(f"      ⚠️  매핑 없음. 전체 API 사용")
        matched_apis = api_analyzers
    
    return matched_apis


def _create_excel(test_cases: list, output_file: Path):
    """
    엑셀 파일 생성
    
    과정:
    1. ExcelWriter 객체 생성
    2. 테스트 케이스 데이터 작성
    3. 파일로 저장
    
    개념:
    - 객체 생성: writer = ExcelWriter()
    - 메서드 호출: writer.write(data)
    """
    print("\n📊 엑셀 파일 생성 중...")
    writer = ExcelWriter()
    writer.write(test_cases)
    writer.save(output_file)
    print(f"   ✅ 저장 완료: {output_file}")


def _print_statistics(test_cases: list):
    """
    추출 통계 출력
    
    출력 내용:
    1. 담당자별 케이스 개수
    2. Method 추출 성공률
    3. 전체 케이스 수
    
    개념:
    - get(key, default): 키가 없으면 기본값 반환
    - sorted(): 정렬된 리스트 반환
    - sum(): 합계 계산
    - 리스트 컴프리헨션: [조건에 맞는 항목 개수]
    """
    print("\n" + "=" * 80)
    print("📈 추출 통계")
    print("=" * 80)
    
    # 담당자별 개수 계산
    file_counts = {}
    for tc in test_cases:
        담당자 = tc.get('담당자', '미지정')
        # 딕셔너리에 없으면 0, 있으면 기존 값에 +1
        file_counts[담당자] = file_counts.get(담당자, 0) + 1
    
    # 담당자별 출력 (정렬)
    for 담당자, count in sorted(file_counts.items()):
        print(f"   {담당자}: {count}개")
    
    # Method 추출 성공률
    method_count = sum(1 for tc in test_cases if tc.get('Method'))
    print(f"\n   Method 추출 성공: {method_count}/{len(test_cases)}개")
    
    # 전체 케이스 수
    print(f"   총 테스트 케이스: {len(test_cases)}개")


if __name__ == '__main__':
    """
    프로그램 시작점
    
    개념:
    - if __name__ == '__main__':
      → 이 파일을 직접 실행했을 때만 main() 호출
      → import로 가져왔을 때는 실행 안 됨
    """
    main()