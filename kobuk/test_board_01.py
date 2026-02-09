import pytest
import allure
import pprint  # 응답 데이터를 구조화하여 출력하기 위해 사용

import pytest
from api_automation.apis.board_api import BoardApi
from api_automation.utils.api_client import ApiClient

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
            
            # 터미널에서 데이터를 확인하고 싶을 때 사용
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
            
            # 박예진님 규격: 타입 검증
            assert isinstance(article.get("id"), int)
            assert isinstance(article.get("title"), str)
            assert str(article.get("id")) == article_id

    # ======= [TC-BD-13] 삭제된 게시글/잘못된 경로 접근 (예외 케이스) =======
    @allure.id("TC-BD-13")
    @allure.story("3. 존재하지 않는 게시글 접근 시 에러 페이지 검증")
    def test_get_deleted_article_error(self, board_api):
        """
        예외 케이스: 삭제된 게시글 ID(67207)로 접근 시 에러 메시지 노출 검증
        """
        deleted_article_id = "67207"

        with allure.step(f"삭제된 게시글 조회 시도 (ID: {deleted_article_id})"):
            response = board_api.get_board_article_detail(deleted_article_id)
            data = response.json()

            # 🚀 여기서 서버가 주는 진짜 에러 구조를 확인하세요!
            print(f"\n\n[DEBUG TC-BD-13] 삭제된 글({deleted_article_id}) 조회 시 서버 응답:")
            pprint.pprint(data)

        with allure.step("에러 메시지 및 응답 규격 검증"):
            # 서버 응답에 따라 status가 fail인지 확인
            assert data.get("_result", {}).get("status") in ["fail", "error"]
            
            # 사용자님이 제공하신 에러 문구가 포함되어 있는지 확인
            # 실제 서버 응답 필드(reason 등)에 따라 수정이 필요할 수 있습니다.
            error_reason = str(data.get("_result", {}).get("reason", ""))
            assert "존재하지 않는" in error_reason or "no_classroom" in error_reason