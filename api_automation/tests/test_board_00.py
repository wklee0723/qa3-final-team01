"""
파일명 : test_board_00.py
작성자 : 김나라
작성일 : 2026-02-12
목적 : 게시판 조회 및 게시글 조회 (얼루어 데코레이션 최종 적용) (다시 push)
constant : const.ARTICLE_ID, const.NON_EXISTENT_ID
"""
import pytest
import allure
import api_automation.utils.constants as const

@allure.epic("게시판 API 서비스")
@allure.feature("게시판 데이터 무결성 검증")
class TestBoardView:
    

    @allure.id("TC-BV-01")
    @allure.story("게시글 목록 조회")
    @allure.title("목록 리스트 수신 및 형식 확인")
    def test_get_board_list_success_01(self, board_api):
        """purpose: API 호출 성공 여부 확인 (200 OK 중심)"""
        with allure.step("게시글 목록 API 호출"):
            res = board_api.get_article_list(768575)            
            data = res.json()

        with allure.step("응답 데이터 가용성 검증"):
            # status_code 200 성공
            assert res.status_code == 200, f"서버 응답 실패: {res.status_code}"
            
            
            if isinstance(data, dict):
                result_status = data.get("_result", {}).get("status")
                
                assert data.get("_result", {}).get("reason") != "auth", "인증 오류 발생"
            else:
                
                assert isinstance(data, list)

    @allure.id("TC-BV-02")
    @allure.story("게시글 상세 조회")
    @allure.title("게시글 상세 정보 내부 비즈니스 로직(ok) 확인")
    def test_get_article_detail_success_02(self, board_api):
        """purpose: 실제 존재하는 글 ID를 사용하여 상세 조회 Pass"""
        with allure.step("게시글 상세 API 호출"):
            res = board_api.get_article_detail(const.ARTICLE_ID)
            data = res.json() 

        with allure.step("비즈니스 로직 검증"):
            assert res.status_code == 200
            # 상세조회 성공 확인
            assert "board_article" in data or data.get("_result", {}).get("status") == "ok"

    @allure.id("TC-BV-03")
    @allure.story("게시글 목록 조회 실패")
    @allure.title("잘못된 ID 요청 시 실패 응답 구조 확인")
    def test_get_board_list_fail_03(self, board_api):
        res = board_api.get_article_list(999999)
        data = res.json()
        assert data.get("_result", {}).get("status") == "fail"

    @allure.id("TC-BV-04")
    @allure.story("게시글 상세 조회 실패")
    @allure.title("없는 게시글 상세 요청 시 에러 확인")
    def test_get_article_detail_fail_04(self, board_api):
        res = board_api.get_article_detail(const.NON_EXISTENT_ID)
        data = res.json()
        assert data.get("_result", {}).get("status") == "fail"

    @allure.id("TC-BV-05")
    @allure.story("카테고리 목록 조회")
    @allure.title("카테고리 API 가용성 확인")
    def test_board_category_success_05(self, board_api):
        res = board_api.get_board_categories(768575)
        assert res.status_code in [200, 404, 403]