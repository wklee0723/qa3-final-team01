# 파일명: test_board_00.py
# 작성자: 김나라
# 작성일: 26/2/5
# 대분류: 게시판 페이지
# 목적: 게시판 접속 & 게시글 조회하는 API 테스트 진행

import pytest
import allure
import pprint

@allure.feature("게시판 API 테스트")
class TestBoard:

    def setup_method(self):
        """테스트 전 필요한 상수 설정"""
        self.course_id = "768575"
        self.article_id = "67214"
        self.deleted_article_id = "67207" # TC-BD-13용 삭제된 게시글 ID

    @allure.id("TC-BD-11")
    @allure.story("1. 게시판 접속 - 코스 정보 조회")
    def test_get_course_info_success(self, board_api):
        """TC-BD-11: 게시판 접속을 위한 코스 정보 조회 검증"""
        # 1. API 호출
        with allure.step(f"코스 정보 조회를 요청합니다. (course_id: {self.course_id})"):
            response = board_api.get_course_info(self.course_id)
            res_data = response.json()
            
            print(f"\n\n[DEBUG TC-BD-11] Course ID {self.course_id} 응답 결과:")
            pprint.pprint(res_data)

        # 2. 공통 응답 및 규격 검증 (예진님 스타일 적용)
        with allure.step("기본 응답 상태 및 데이터 타입을 검증합니다."):
            assert response.status_code == 200
            assert res_data.get("_result", {}).get("status") == "ok"
            # 필수 객체 존재 확인 및 타입 검증
            assert "course" in res_data
            assert isinstance(res_data["course"], dict)

        # 3. 데이터 상세 검증
        with allure.step("코스 상세 정보를 데이터 레벨에서 검증합니다."):
            actual_id = str(res_data["course"].get("id"))
            assert actual_id == self.course_id, f"조회된 코스 ID가 요청값과 다릅니다. (기대: {self.course_id}, 실제: {actual_id})"
            # 추가 권장 검증: 코스 이름 필드 타입 확인
            assert isinstance(res_data["course"].get("title"), str)

    @allure.id("TC-BD-12")
    @allure.story("2. 게시글 상세 조회")
    @pytest.mark.parametrize("article_id", ["67214", "67162"]) # 팀원 샘플 방식 적용
    def test_get_board_article_detail_success(self, board_api, article_id):
        """TC-BD-12: 게시글 상세 데이터 로드 검증 (정상 케이스)"""
        # 1. API 호출
        with allure.step(f"게시글 상세 정보 조회를 요청합니다. (article_id: {article_id})"):
            response = board_api.get_board_article_detail(article_id)
            res_data = response.json()

            print(f"\n\n[DEBUG TC-BD-12] Article ID {article_id} 상세 조회 결과:")
            pprint.pprint(res_data)

        # 2. 공통 응답 및 계층 구조 검증
        with allure.step("기본 응답 상태와 객체 계층 구조를 검증합니다."):
            assert response.status_code == 200
            assert res_data.get("_result", {}).get("status") == "ok"
            assert "board_article" in res_data

        # 3. 데이터 상세 검증 (타입 검증 포함)
        with allure.step("게시글 상세 내용의 타입과 값을 검증합니다."):
            article_info = res_data.get("board_article", {})
            actual_id = str(article_info.get("id"))
            
            assert actual_id == article_id, f"게시글 ID 불일치 (기대: {article_id}, 실제: {actual_id})"
            # 예진님 규격: 필수 필드 타입 체크
            assert isinstance(article_info.get("title"), str)
            assert isinstance(article_info.get("content"), str)
            assert "view_count" in article_info

    @allure.id("TC-BD-13")
    @allure.story("3. 존재하지 않는 게시글 접근 시 에러 페이지 검증")
    def test_get_deleted_article_error(self, board_api):
        """
        TC-BD-13: 삭제된 게시글/잘못된 경로 접근 시 에러 메시지 노출 검증
        """
        # 1. API 호출
        with allure.step(f"삭제된 게시글 조회를 시도합니다. (ID: {self.deleted_article_id})"):
            response = board_api.get_board_article_detail(self.deleted_article_id)
            res_data = response.json()

            print(f"\n\n[DEBUG TC-BD-13] 삭제된 글({self.deleted_article_id}) 응답 결과:")
            pprint.pprint(res_data)

        # 2. 에러 페이지 응답 규격 검증
        with allure.step("에러 응답 상태와 메시지를 검증합니다."):
            # 상태 코드가 200이더라도 비즈니스 로직상 'fail'인지 확인
            assert res_data.get("_result", {}).get("status") in ["fail", "error"]
            
            # 제공된 에러 메시지 명세 검증
            error_reason = str(res_data.get("_result", {}).get("reason", ""))
            
            # 제목 및 상세 설명 포함 여부 체크
            expected_title_part = "존재하지 않는"
            expected_desc_part = "URL 정보가 올바른지 확인해주세요."
            
            assert expected_title_part in error_reason or "no_classroom" in error_reason, "에러 타이틀 미노출"
            assert expected_desc_part in error_reason, "에러 상세 설명 미노출"

        with allure.step("응답 데이터 타입을 검증합니다."):
            assert isinstance(res_data.get("_result"), dict)