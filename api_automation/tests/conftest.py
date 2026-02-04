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
    - 의존성 주입(Dependency Injection): 
      dashboard_api를 만들 때 필요한 api_client를 자동으로 받아옴
    - 테스트 함수에서 dashboard_api만 선언하면 자동으로 준비됨
    
    Args:
        api_client: 위의 api_client fixture가 자동 주입됨
    
    Returns:
        DashboardApi: Dashboard API 호출 메서드를 가진 객체
    """
    return DashboardApi(api_client)