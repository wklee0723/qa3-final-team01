"""
파일명 : test_board_00.py
작성자 : 나나
대분류 : 게시판 API 테스트
내용 : 게시판 기본 조회 기능(목록, 상세, 카테고리) 정상 및 네거티브 테스트
상수 : 
    CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    ARTICLE_ID = "67214"
    NON_EXISTENT_ID = "99999999"
"""

import pytest
import allure
from api_automation.utils.config import BoardConstant

@allure.epic("게시판 관리")
@allure.feature("게시판 조회 API 테스트 - 최종 가이드 적용")
class TestBoard:

    @allure.id("TC-BD-15")
    @allure.story("게시글 목록 조회 성공 검증")
    def test_get_article_list_success(self, board_api):
        """1. 게시글 목록이 정상적으로 불러와지는지 확인"""
        response = board_api.get_article_list()
        data = response.json()
        status = data.get("_result", {}).get("status")
        assert status == "ok", f"목록 조회 실패! 서버 메시지: {data.get('_result', {}).get('message')}"
        assert "articles" in data

    @allure.id("TC-BD-16")
    @allure.story("게시글 상세 조회 성공 검증")
    def test_get_article_detail_success(self, board_api):
        """2. 특정 게시글의 상세 내용이 정상인지 확인"""
        response = board_api.get_article_detail()
        data = response.json()
        status = data.get("_result", {}).get("status")
        assert status == "ok"
        assert isinstance(data.get("article", {}).get("title"), str)

    @allure.id("TC-BD-17,18")
    @allure.story("조회 API 네거티브 테스트 (잘못된 ID)")
    @pytest.mark.parametrize("target_type, invalid_id, tc_id", [
        ("classroom", "invalid_id_123", "TC-BD-17"),  # 3. 잘못된 클래스룸 ID
        ("article", BoardConstant.non_existent_id, "TC-BD-18") # 4. 존재하지 않는 게시글 ID
    ])
    def test_get_board_negative(self, board_api, target_type, invalid_id, tc_id):
        """네거티브 테스트 2종을 파라미터화로 처리"""
        allure.dynamic.id(tc_id)
        if target_type == "classroom":
            response = board_api.get_article_list(classroom_id=invalid_id)
        else:
            response = board_api.get_article_detail(article_id=invalid_id)
            
        data = response.json()
        print(f"\n[{tc_id} 분석] {target_type} 에러 테스트 | 서버 메시지: {data.get('_result', {}).get('message')}")
        assert data.get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-19")
    @allure.story("게시판 카테고리 목록 조회")
    def test_get_board_categories_05(self, board_api):
        """5. 게시판 내 설정된 카테고리 리스트 조회 확인"""
        response = board_api.get_board_categories()
        assert response.json().get("_result", {}).get("status") == "ok"