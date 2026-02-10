import pytest
from utils.api_client import ApiClient
from api_automation.utils.config import COMMON_HEADERS  ##유승수코치님 피드백 반영

@pytest.fixture(scope="session")
def api_client():
    """
    테스트 전체에서 재사용되는 API 클라이언트
    """
    return ApiClient()








#===== 채은영 ======

# tests/conftest.py
from apis.dashboard_api import DashboardApi

@pytest.fixture(scope="session")
def dashboard_api(api_client):
    """
    Dashboard API 테스트용 fixture
    
    개념:
    - dashboard_api를 만들 때 위의 api_client를 자동으로 받아옴
    -dashboard_api를 간편하게 사용 가능
    """
    return DashboardApi(api_client)



# ===== 김나라 (게시판) ===== 
@pytest.fixture(scope="function")
def board_api(api_client):
    """게시판 조회용 API 피스처"""
    return BoardApi(api_client)

@pytest.fixture(scope="function")
def board_actions_api(api_client):
    """게시판 액션(등록/수정/삭제) API 피스처"""
    return BoardActionsApi(api_client)

@pytest.fixture(scope="session", autouse=True)
def setup_test_environment():
    """테스트 시작/종료 로그 출력"""
    print("\n[INFO] 게시판 API 자동화 테스트를 시작합니다. (작성자: NARA)")
    yield
    print("\n[INFO] 모든 테스트가 완료되었습니다.")