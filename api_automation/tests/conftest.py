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
    - 이렇게 하면 모든 테스트에서 dashboard_api를 간편하게 사용 가능
    """
    return DashboardApi(api_client)
