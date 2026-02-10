import sys
import os
import pytest
import allure
import pprint

# 1. 경로 설정 (최상단 배치: ModuleNotFoundError 방지)
# 현재 파일(kobuk/test_board_01.py) 기준 상위상위 폴더를 경로에 추가합니다.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_automation.apis.board_api import BoardApi
from api_automation.utils.api_client import ApiClient

# 2. 전용 Fixture 설정 (파일 추가 없이 board_api를 사용하기 위함)
@pytest.fixture
def board_api():
    return BoardApi(ApiClient())

@allure.feature("게시판 API 테스트 - 조회")
class TestBoard:

    # ======= [TC-BD-11] 코스 정보 조회 =======
    @allure.id("TC-BD-11")
    @allure.story("1. 게시판 접속 - 코스 정보 조회")
    @pytest.mark.parametrize("course_id", ["768575"])
    def test_get_course_info_success(self, board_api, course_id):
        """정상 케이스: 코스 정보 조회 시 필수 필드 존재 여부 및 타입 검증"""
        with allure.step(f"코스 정보 조회 요청 (ID: {course_id})"):
            response = board_api.get_course_info(course_id)
            data = response.json()
            
            print(f"\n\n[DEBUG TC-BD-11] Course ID {course_id} 응답 결과:")
            pprint.pprint(data)
            assert response.status_code == 200

        with allure.step("응답 데이터 규격 검증"):
            assert "_result" in data
            assert "course" in data
            assert data["_result"].get("status") == "ok"
            assert str(data["course"].get("id")) == course_id

    # ======= [TC-BD-12] 게시글 상세 조회 =======
    @allure.id("TC-BD-12")
    @allure.story("2. 게시글 상세 조회")
    @pytest.mark.parametrize("article_id", ["67214", "67162"])
    def test_get_board_article_detail_success(self, board_api, article_id):
        """정상 케이스: 게시글 상세 데이터의 계층 구조 및 필드 타입 검증"""
        with allure.step(f"게시글 상세 조회 요청 (ID: {article_id})"):
            response = board_api.get_board_article_detail(article_id)
            data = response.json()

            print(f"\n\n[DEBUG TC-BD-12] Article ID {article_id} 상세 조회 결과:")
            pprint.pprint(data)
            assert response.status_code == 200

        with allure.step("응답 데이터 계층 구조 검증"):
            assert "board_article" in data
            article = data["board_article"]
            assert isinstance(article.get("id"), int)
            assert isinstance(article.get("title"), str)
            assert str(article.get("id")) == article_id

    # ======= [TC-BD-13] 삭제된 게시글/잘못된 경로 접근 (예외 케이스) =======
    @allure.id("TC-BD-13")
    @allure.story("3. 존재하지 않는 게시글 접근 시 에러 페이지 검증")
    def test_get_deleted_article_error(self, board_api):
        """예외 케이스: 삭제된 게시글 ID(67207)로 접근 시 에러 메시지 노출 검증"""
        deleted_article_id = "67207"
        with allure.step(f"삭제된 게시글 조회 시도 (ID: {deleted_article_id})"):
            response = board_api.get_board_article_detail(deleted_article_id)
            data = response.json()

            print(f"\n\n[DEBUG TC-BD-13] 삭제된 글({deleted_article_id}) 조회 시 서버 응답:")
            pprint.pprint(data)

        with allure.step("에러 메시지 및 응답 규격 검증"):
            assert data.get("_result", {}).get("status") in ["fail", "error"]
            error_reason = str(data.get("_result", {}).get("reason", ""))
            assert "존재하지 않는" in error_reason or "no_classroom" in error_reason