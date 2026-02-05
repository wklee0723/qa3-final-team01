import pytest
from utils.api_client import ApiClient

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





#===== 김나라 2026.02.05 ======
# 파일 최상단 import문에 아래 내용이 없다면 추가해 주세요.
from api_automation.apis.board_api import BoardApi
from api_automation.apis.board_actions_api import BoardActionsApi


# 동적 headers(COMMON_HEADERS)를 사용하게 연결만 해줍니다.
@pytest.fixture(scope="session")
def headers():
    """
    기존 하드코딩 토큰 대신 config.py의 동적 토큰을 참조하여 
    CI/CD 환경에서도 끊기지 않게 합니다.
    """
    return COMMON_HEADERS

# [사용자 추가 영역] 게시판 테스트용 Fixture
@pytest.fixture(scope="session")
def board_api(api_client):
    """게시판 조회 API"""
    return BoardApi(api_client)

@pytest.fixture(scope="session")
def board_actions_api(api_client):
    """게시판 액션(생성/수정/삭제) API"""
    return BoardActionsApi(api_client)

### CI/CD 에 필요한지 확인 필요
#import pytest
#from api_automation.utils.api_client import ApiClient # 경로를 api_automation 포함으로 통일
#from api_automation.utils.config import COMMON_HEADERS # 이 줄이 반드시 있어야 합니다!

