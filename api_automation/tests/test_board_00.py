import pytest
import allure

@allure.feature("게시판 API 테스트")
class TestBoard:

    @allure.id("TC-BD-11")
    @allure.story("1. 게시판 접속 - 코스 정보 조회")
    def test_get_course_info_success(self, board_api):
        """
        TC-BD-11: 게시판 접속을 위한 코스 정보 조회 검증
        URL: https://api-rest.elice.io/org/qatrack/course/get/?course_id=768575
        """
        course_id = "768575"

        with allure.step(f"코스 정보 GET 요청 (course_id: {course_id})"):
            # 실제 명세대로 쿼리 파라미터를 사용하여 요청
            response = board_api.get_course_info(course_id)
            assert response.status_code == 200, f"요청 실패: {response.text}"
            
            res_data = response.json()
            
        with allure.step("응답 데이터 필드 검증"):
            # 1. API 성공 여부 확인
            assert res_data.get("_result", {}).get("status") == "ok", "API 응답 상태가 'ok'가 아닙니다."

            # 2. 'course' 객체 존재 여부만 확인 (NAME이 없으므로 존재 여부와 ID만 체크)
            assert "course" in res_data, "응답에 'course' 객체가 없습니다."
            
            # 3. ID 값 일치 여부 확인 (가장 확실한 검증 지표)
            actual_course_id = str(res_data["course"].get("id"))
            assert actual_course_id == course_id, f"코스 ID 불일치 (기대: {course_id}, 실제: {actual_course_id})"

    @allure.id("TC-BD-12")
    @allure.story("2. 게시글 상세 조회")
    def test_get_board_article_detail_success(self, board_api):
        """TC-BD-12: 게시글 상세 데이터 로드 검증"""
        article_id = "67214"

        with allure.step(f"게시글 상세 조회 요청 (ID: {article_id})"):
            response = board_api.get_board_article_detail(article_id)
            assert response.status_code == 200
            
            res_data = response.json()
            
            # 응답 구조에 맞게 board_article 내부의 id를 확인
            article_info = res_data.get("board_article", {})
            assert str(article_info.get("id")) == article_id, "게시글 ID가 일치하지 않습니다."