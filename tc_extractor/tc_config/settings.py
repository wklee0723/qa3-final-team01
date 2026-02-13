"""
설정 파일 - 경로와 매핑 정보

주요 개념:
- Path: 파일 경로를 다루는 객체 (os.path보다 편리함)
- __file__: 현재 실행 중인 파일의 경로
- .parent: 상위 폴더로 이동
- 상대 경로: 현재 위치 기준으로 경로 지정 (다른 PC에서도 동작)
"""

from pathlib import Path

# ==================== 경로 설정 ====================

# 현재 파일 위치 기준으로 프로젝트 루트 찾기
# settings.py → config → tc_extractor → qa3-final-team01
# 개념: .parent로 3단계 위로 이동
PROJECT_ROOT = Path(__file__).parent.parent.parent

# API 파일 경로 (상대 경로 사용)
# 예: C:\elice\qa3-final-team01\api_automation\apis
APIS_FOLDER = PROJECT_ROOT / 'api_automation' / 'apis'

# 테스트 파일 경로
# 예: C:\elice\qa3-final-team01\api_automation\tests
TESTS_FOLDER = PROJECT_ROOT / 'api_automation' / 'tests'

# 출력 디렉토리
# 예: C:\elice\qa3-final-team01\api_automation\tc_outputs
OUTPUT_DIR = PROJECT_ROOT / 'api_automation' / 'tc_outputs'

# 기본 파일명 (버전 번호는 자동으로 붙음)
# 예: test_cases_v1.xlsx, test_cases_v2.xlsx
BASE_FILENAME = 'test_cases'


# ==================== 테스트-API 매핑 ====================

# 테스트 파일과 API 파일 매핑
# 키: 테스트 파일명 (확장자 제외)
# 값: 사용할 API 파일명 리스트
# 
# 개념:
# - 하나의 테스트 파일이 여러 API 파일을 사용할 수 있음
# - 리스트로 지정하면 해당 API들만 참조
# - 매핑이 없으면 모든 API 파일 사용
TEST_TO_API_MAPPING = {
    'test_board_00': ['board_api'],
    'test_board_actions_00': ['board_actions_api'],
    'test_class_home': ['class_home_api'],
    'test_classlist': ['classlist_api'],
    'test_classlist_': ['classlist_api'],
    'test_schedule': ['schedule_api'],
    'test_coursedashboard': ['dashboard_api'],
    'test_course': ['course_api'],
    'test_exam_flow': ['exam_api'],
}
