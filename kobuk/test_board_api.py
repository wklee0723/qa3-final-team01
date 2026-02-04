import pytest
import requests
import allure
from api_automation.utils.config import BASE_REST_URL, COMMON_HEADERS, ORG_NAME

# [참조] 팀원들의 공통 설정이나 api_client가 필요한 경우 conftest를 활용할 수 있습니다.
# pytest_plugins = ["api_automation.tests.conftest"]

@allure.feature("게시판 API")
class TestBoardAPI:

    @allure.story("1. 게시판 접속 - 코스 정보 조회")
    def test_get_course_info(self):
        """게시판 접속을 위한 코스 정보 조회 API 테스트"""
        endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/course/get/"
        params = {"course_id": "768575"}
        
        with allure.step("코스 정보 GET 요청"):
            response = requests.get(endpoint, headers=COMMON_HEADERS, params=params)
        
        assert response.status_code == 200, f"요청 실패: {response.text}"
        print(f"[DEBUG] Course Info: {response.json().get('title', 'No Title')}")

    @allure.story("2. 게시글 상세 조회")
    def test_get_board_article_detail(self):
        """특정 게시물을 클릭했을 때 상세 데이터를 불러오는 API 테스트"""
        endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/get/"
        params = {"board_article_id": "67162"}

        with allure.step(f"게시글 상세 정보 요청 (ID: {params['board_article_id']})"):
            response = requests.get(endpoint, headers=COMMON_HEADERS, params=params)

        assert response.status_code == 200, f"요청 실패: {response.text}"
        print(f"[DEBUG] Article Detail: {response.json().get('title', 'No Title')}")

    @allure.story("3. 게시글 좋아요")
    def test_add_board_article_like(self):
        """게시글 좋아요 버튼 클릭 API 테스트 (POST, form-data)"""
        endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/add/"
        payload = {"board_article_id": "67135"}

        with allure.step(f"게시글 좋아요 요청 (ID: {payload['board_article_id']})"):
            # data= 인자를 사용하면 자동으로 form-data 형식으로 전송됩니다.
            response = requests.post(endpoint, headers=COMMON_HEADERS, data=payload)

        # 성공 시 200 또는 201 응답 확인
        assert response.status_code in [200, 201], f"요청 실패: {response.text}"
        print(f"[DEBUG] Like Result: {response.json()}")