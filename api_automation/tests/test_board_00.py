import pytest
import allure

@allure.feature("게시판 API 테스트")
class TestBoard:

    @allure.id("TC-BD-11")
    @allure.story("1. 게시판 접속 - 코스 정보 조회")
    def test_get_course_info_success(self, board_api):
        """TC-BD-11: 게시판 접속을 위한 코스 정보 조회 검증"""
        course_id = "768575"

        with allure.step(f"코스 정보 GET 요청 (ID: {course_id})"):
            response = board_api.get_course_info(course_id)
            assert response.status_code == 200, f"요청 실패: {response.text}"
            
            res_data = response.json()
            
            # ✅ 수정 포인트: 응답 최상위가 아닌 'course' 객체 내부를 확인합니다.
            assert "course" in res_data, "응답 데이터에 'course' 키가 없습니다."
            course_info = res_data.get("course", {})
            
            # 'title' 대신 실제 데이터에 존재하는 'name' 또는 'id'로 검증합니다.
            assert "name" in course_info, f"코스 정보에 'name' 필드가 없습니다: {course_info}"
            assert str(course_info.get("id")) == course_id, "조회된 코스 ID가 일치하지 않습니다."

    @allure.id("TC-BD-12")
    @allure.story("2. 게시글 상세 조회")
    def test_get_board_article_detail_success(self, board_api):
        """TC-BD-12: 특정 게시글 클릭 시 상세 데이터 로드 검증"""
        article_id = "67162"

        with allure.step(f"게시글 상세 조회 요청 (ID: {article_id})"):
            response = board_api.get_board_article_detail(article_id)
            assert response.status_code == 200, f"요청 실패: {response.text}"
            
            res_data = response.json()
            
            # ✅ 수정 포인트: 'id'는 최상위가 아니라 'board_article' 내부에 있습니다.
            # None == '67162' 에러를 방지하기 위해 올바른 경로로 접근합니다.
            assert "board_article" in res_data, "응답 데이터에 'board_article' 키가 없습니다."
            article_info = res_data.get("board_article", {})
            actual_id = article_info.get("id")

            # 검증: 숫자형과 문자형 비교를 위해 둘 다 str로 변환하여 비교합니다.
            assert str(actual_id) == str(article_id), f"조회된 게시글 ID가 일치하지 않습니다. (기대: {article_id}, 실제: {actual_id})"