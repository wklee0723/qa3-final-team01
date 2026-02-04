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
def api_client():
    """
    테스트 전체에서 재사용되는 API 클라이언트
    
    개념:
    - fixture: pytest에서 테스트에 필요한 것들을 미리 준비해주는 기능
    - scope="session": 모든 테스트가 끝날 때까지 한 번만 만들어서 재사용
    """
    return ApiClient()


@pytest.fixture(scope="session")
def dashboard_api(api_client):
    """
    Dashboard API 테스트용 fixture
    
    개념:
    - dashboard_api를 만들 때 위의 api_client를 자동으로 받아옴
    - 이렇게 하면 모든 테스트에서 dashboard_api를 간편하게 사용 가능
    """
    return DashboardApi(api_client)


@pytest.fixture
def headers():
    """
    API 요청에 필요한 HTTP 헤더
    
    개념:
    - headers: HTTP 요청 시 함께 보내는 메타정보
    - Authorization: 인증 토큰 (Bearer 방식)
    - scope가 없으면 매 테스트마다 새로 생성됨
    """
    return {
        'Accept': '*/*',
        'Accept-Encoding': 'gzip, deflate, br, zstd',
        'Accept-Language': 'ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7',
        'Authorization': 'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJfaWQiOjg4NjcyNTYsIm5vbmNlIjoibXl3MkY5OUtvOUpiUnp2SSIsImlhdCI6MTc2NjAyODM4NCwiaXNzIjoiZWxpY2UtYWNjb3VudC1hcGkifQ.wOMdX4eIZH_yNhHpoSOZSRdbRkV6oXgiNt7uNTrSrCM',
        'Cache-Control': 'no-cache',
        'Origin': 'https://qatrack.elice.io',
        'Pragma': 'no-cache',
        'Referer': 'https://qatrack.elice.io/',
        'Sec-Ch-Ua': '"Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"',
        'Sec-Ch-Ua-Mobile': '?0',
        'Sec-Ch-Ua-Platform': '"Windows"',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'same-site',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
        'X-Elice-Org-Name-Short': 'qatrack',
    }





## 김나라 2026.02.05
# 파일 최상단 import문에 아래 내용이 없다면 추가해 주세요.
from api_automation.apis.board_api import BoardApi
from api_automation.apis.board_actions_api import BoardActionsApi

# ... (기존 팀원들의 api_client, dashboard_api, headers 코드는 그대로 둡니다) ...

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

### CI/CD
#import pytest
#from api_automation.utils.api_client import ApiClient # 경로를 api_automation 포함으로 통일
#from api_automation.utils.config import COMMON_HEADERS # 이 줄이 반드시 있어야 합니다!

