import pytest
import os
import sys

# 1. 현재 파일(conftest.py)의 위치를 기준으로 api_automation 폴더를 찾아서 패스에 추가
# 이 작업이 성공해야 apis, utils 폴더를 인식합니다.
current_dir = os.path.dirname(os.path.abspath(__file__)) # tests 폴더
base_dir = os.path.abspath(os.path.join(current_dir, "..")) # api_automation 폴더

if base_dir not in sys.path:
    sys.path.insert(0, base_dir)

# 2. 임포트 시도 (나나님 폴더명인 'apis' 사용)
try:
    from apis.board_api import BoardApi
    from apis.board_actions_api import BoardActionsApi
    from apis.dashboard_api import DashboardApi # 은영님 대시보드
    from utils.api_client import ApiClient
except ImportError as e:
    print(f"\n[DEBUG] 현재 sys.path: {sys.path}")
    print(f"\n[ERROR] 임포트 실패! 폴더명이나 __init__.py를 확인하세요: {e}")
    raise

@pytest.fixture(scope="session")
def api_client():
    """테스트 전체에서 재사용되는 API 클라이언트"""
    return ApiClient()

# ===== 채은영 (대시보드) =====
@pytest.fixture(scope="session")
def dashboard_api(api_client):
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
    print("\n[INFO] 게시판 API 자동화 테스트를 시작합니다. (작성자: 김나라 / 2026.02.11)")
    yield
    print("\n[INFO] 모든 테스트가 완료되었습니다.")