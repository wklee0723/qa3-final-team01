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





"""
파일명 : conftest.py
작성자 : 김나라
대분류 : 테스트 설정 및 피스처
내용 : 게시판 API 테스트를 위한 공통 피스처 설정 (BoardActionsApi 객체 주입)
"""

import pytest
# 유코치님 피드백 반영 - 절대 경로 임포트 방식
from api_automation.apis.board_actions_api import BoardActionsApi

@pytest.fixture(scope="function")
def board_actions_api(api_client):
    """
    게시판 액션 API 객체를 생성하여 테스트 함수에 주입하는 피스처.
    api_client는 기존 시스템에서 제공하는 공통 API 클라이언트 세션을 사용합니다.
    """
    # BoardActionsApi 클래스를 인스턴스화하여 반환
    return BoardActionsApi(api_client)

@pytest.fixture(scope="session", autouse=True)
def setup_test_environment():
    """
    테스트 시작 전 환경 설정이나 로그 출력을 위한 세션 범위 피스처입니다.
    유코치님 가이드에 따라 테스트 시작 시점에 사용자 정보를 확인합니다.
    """
    print("\n[INFO] 게시판 API 자동화 테스트를 시작합니다. (작성자: NARA)")
    yield
    print("\n[INFO] 모든 테스트가 완료되었습니다.")