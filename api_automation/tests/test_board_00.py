import pytest
import allure
from api_automation.apis.board_api import BoardApi

@pytest.fixture
def board_api(api_client):
    """Board API 테스트를 위한 fixture (conftest의 api_client 활용)"""
    return BoardApi(api_client)

@allure.feature("게시판 API - 조회")
class TestBoard:

    @allure.id("TC-BD-11")
    @allure.story("1. 게시판 접속 - 코스 정보 조회")
    def test_get_course_info_success(self, board_api):
        """TC-BD-11: 게시판 접속을 위한 코스 정보 조회 검증"""
        course_id = "768575"
        
        with allure.step(f"코스 정보 GET 요청 (ID: {course_id})"):
            response = board_api.get_course_info(course_id)
        
        assert response.status_code == 200, f"요청 실패: {response.text}"
        assert "title" in response.json()

    @allure.id("TC-BD-12")
    @allure.story("2. 게시글 상세 조회")
    def test_get_board_article_detail_success(self, board_api):
        """TC-BD-12: 특정 게시글 클릭 시 상세 데이터 로드 검증"""
        article_id = "67162"

        with allure.step(f"게시글 상세 정보 요청 (ID: {article_id})"):
            response = board_api.get_board_article_detail(article_id)

        assert response.status_code == 200, f"요청 실패: {response.text}"
        # 응답 데이터 중 ID 값 일치 여부 확인
        res_data = response.json()
        assert str(res_data.get("id")) == article_id or res_data.get("id") == int(article_id)