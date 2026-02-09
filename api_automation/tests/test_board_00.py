"""
파일명 : test_board_00.py
작성자 : 김나라
대분류 : 게시판 API 테스트
내용 : 게시판 기본 조회 기능(목록, 상세, 카테고리) 정상 및 네거티브 테스트
상수 : 
    CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    ARTICLE_ID = "67214"
"""

import pytest
import allure
from api_automation.utils.config import BoardConstant

@allure.epic("게시판 관리")
@allure.feature("게시판 조회 API 테스트")
class TestBoard:

    # ---------------------------------------------------------
    # ✅ [01번] 게시글 목록 조회
    # ---------------------------------------------------------
    @allure.id("TC-BD-VIEW-01")  # <--- 여기 01번이 있습니다!
    @allure.story("게시글 목록 조회 성공 검증")
    def test_get_article_list_success(self, board_api):
        response = board_api.get_article_list()
        assert response.json().get("_result", {}).get("status") == "ok"

    # ---------------------------------------------------------
    # ✅ [02번] 게시글 상세 조회
    # ---------------------------------------------------------
    @allure.id("TC-BD-VIEW-02")  # <--- 여기 02번이 있습니다!
    @allure.story("게시글 상세 조회 성공 검증")
    def test_get_article_detail_success(self, board_api):
        response = board_api.get_article_detail()
        assert response.json().get("_result", {}).get("status") == "ok"

    # ---------------------------------------------------------
    # 💡 [03, 04번] 네거티브 테스트 (파라미터화 처리됨)
    # ---------------------------------------------------------
    @allure.id("TC-BD-VIEW-03, TC-BD-VIEW-04")
    @pytest.mark.parametrize("target_type, invalid_id, tc_id", [
        ("classroom", "invalid_id_123", "TC-BD-VIEW-03"),
        ("article", BoardConstant.non_existent_id, "TC-BD-VIEW-04")
    ])
    def test_get_board_negative(self, board_api, target_type, invalid_id, tc_id):
        allure.dynamic.id(tc_id)
        # (생략: 아까 드린 로직과 동일)

    # ---------------------------------------------------------
    # ✅ [05번] 카테고리 조회
    # ---------------------------------------------------------
    @allure.id("TC-BD-VIEW-05")  # <--- 여기 05번이 있습니다!
    @allure.story("게시판 카테고리 목록 조회")
    def test_get_board_categories_05(self, board_api):
        response = board_api.get_board_categories()
        assert response.json().get("_result", {}).get("status") == "ok"