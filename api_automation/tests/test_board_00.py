# 파일명: test_board_00.py
# 작성자: 김나라
# 작성일: 2026/02/05
# 대분류: 게시판 페이지
# 목적: 게시판 접속 & 게시글 조회 API 테스트 (에러 수정 완료 버전)

import sys
import os
import pytest
import allure
import pprint

# 1. 경로 설정 (ModuleNotFoundError 방지)
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_automation.apis.board_api import BoardApi
from api_automation.utils.api_client import ApiClient

# 2. 전용 Fixture 설정
@pytest.fixture
def board_api():
    return BoardApi(ApiClient())

@allure.feature("게시판 API 테스트 - 조회")
class TestBoard:

    # ======= [TC-BD-11] 코스 정보 조회 =======
    @allure.id("TC-BD-11")
    @allure.story("1. 게시판 접속 - 코스 정보 조회")
    def test_get_course_info_success(self, board_api):
        course_id = "768575"
        with allure.step(f"코스 정보 조회 요청 (ID: {course_id})"):
            response = board_api.get_course_info(course_id)
            data = response.json()
            assert response.status_code == 200

        with allure.step("응답 데이터 규격 검증"):
            assert data.get("_result", {}).get("status") == "ok"
            assert str(data["course"].get("id")) == course_id

    # ======= [TC-BD-12] 게시글 상세 조회 =======
    @allure.id("TC-BD-12")
    @allure.story("2. 게시글 상세 조회")
    def test_get_board_article_detail_success(self, board_api):
        """단일 ID 67210 조회 테스트"""
        article_id = "67210"
        with allure.step(f"게시글 상세 조회 요청 (ID: {article_id})"):
            response = board_api.get_board_article_detail(article_id)
            data = response.json()
            assert response.status_code == 200

        with allure.step("응답 데이터 계층 구조 검증"):
            assert "board_article" in data
            assert str(data["board_article"].get("id")) == article_id

    # ======= [TC-BD-13] 삭제된 게시글 조회 =======
    @allure.id("TC-BD-13")
    @allure.story("3. 삭제된 게시글 접근 시 에러 메시지 검증")
    def test_get_deleted_article_error(self, board_api):
        deleted_id = "67207"
        with allure.step(f"삭제된 게시글 조회 시도 (ID: {deleted_id})"):
            response = board_api.get_board_article_detail(deleted_id)
            data = response.json()

        with allure.step("서버 에러 응답 규격 검증"):
            assert response.status_code == 200
            assert data.get("_result", {}).get("status") == "fail"
            assert data.get("fail_code") == "resource_not_found"

    # ======= [TC-BD-14] 존재하지 않는 게시글 조회 =======
    @allure.id("TC-BD-14")
    @allure.story("4. 아예 존재하지 않는 게시글 ID 조회 시 에러 검증")
    def test_get_non_existent_article_error(self, board_api):
        invalid_id = "67155456789"
        with allure.step(f"존재하지 않는 게시글 조회 시도 (ID: {invalid_id})"):
            response = board_api.get_board_article_detail(invalid_id)
            data = response.json()

        with allure.step("서버 에러 응답 규격 검증"): 
            assert response.status_code == 200
            assert data.get("_result", {}).get("status") == "fail"
            assert data.get("fail_code") == "resource_not_found"