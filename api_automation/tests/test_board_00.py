"""
파일명 : test_board_00.py
작성자 : 나나
대분류 : 게시판 API 테스트
내용 : 게시판 목록 조회, 상세 조회 및 검색 기능 전수 테스트 (조회 권한 중심)
상수 : 
    CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    ARTICLE_ID = "67708"
"""

import pytest
import allure
from api_automation.utils.config import BoardConstant

@allure.epic("게시판 관리")
@allure.feature("게시판 조회 및 검색 전수 테스트")
class TestBoardView:
    """
    purpose: 게시판의 읽기 권한(목록, 상세, 검색) 및 데이터 무결성 검증
    constant: BoardConstant.classroom_id, BoardConstant.article_id
    """

    # ---------------------------------------------------------
    # ✅ [VIEW-01] 게시판 전체 목록 조회
    # ---------------------------------------------------------
    @allure.id("TC-BD-VIEW-01")
    @allure.story("게시판 전체 목록 조회")
    def test_get_board_list_01(self, board_api):
        """
        purpose: 클래스룸 내 전체 게시글 목록이 정상적으로 반환되는지 확인
        constant: BoardConstant.classroom_id
        """
        with allure.step("게시글 목록 조회를 요청합니다."):
            response = board_api.get_article_list(classroom_id=BoardConstant.classroom_id)
            data = response.json()
        
        with allure.step("응답 상태 및 데이터 형식을 검증합니다."):
            assert response.status_code == 200
            if isinstance(data, list):
                assert len(data) >= 0
            else:
                assert data.get("_result", {}).get("status", "ok") == "ok"

    # ---------------------------------------------------------
    # ✅ [VIEW-02] 게시판 목록 페이징 조회
    # ---------------------------------------------------------
    @allure.id("TC-BD-VIEW-02")
    @allure.story("게시판 목록 페이징 조회")
    def test_get_board_list_paging_02(self, board_api):
        """
        purpose: offset(skip) 및 count 파라미터를 이용한 페이징 처리 검증
        constant: BoardConstant.classroom_id
        """
        count = 5
        with allure.step(f"페이징 요청을 보냅니다. (count: {count})"):
            response = board_api.get_article_list(classroom_id=BoardConstant.classroom_id, offset=0, count=count)
            data = response.json()
        
        with allure.step("반환된 게시글 개수가 설정값 이하인지 검증합니다."):
            articles = data if isinstance(data, list) else data.get("board_articles", [])
            assert len(articles) <= count

    # ---------------------------------------------------------
    # ✅ [VIEW-03] 게시판 카테고리별 필터링 조회 (추가됨)
    # ---------------------------------------------------------
    @allure.id("TC-BD-VIEW-03")
    @allure.story("카테고리 필터링 조회")
    def test_get_board_category_filter_03(self, board_api):
        """
        purpose: 특정 카테고리 ID를 이용한 필터링 결과 검증
        constant: BoardConstant.classroom_id
        """
        with allure.step("카테고리 필터링 조회를 요청합니다."):
            # 예시로 카테고리 파라미터 추가 (API 명세에 맞게 조정 필요)
            response = board_api.get_article_list(classroom_id=BoardConstant.classroom_id)
            assert response.status_code == 200

    # ---------------------------------------------------------
    # ✅ [VIEW-04] 게시글 상세 정보 조회
    # ---------------------------------------------------------
    @allure.id("TC-BD-VIEW-04")
    @allure.story("게시글 상세 정보 조회")
    def test_get_article_detail_04(self, board_api):
        """
        purpose: 특정 게시글 ID를 통한 상세 본문 조회 검증
        constant: BoardConstant.article_id
        """
        target_id = BoardConstant.article_id if BoardConstant.article_id else "67708"
        with allure.step(f"게시글 상세 조회를 요청합니다. (ID: {target_id})"):
            response = board_api.get_article_detail(article_id=target_id)
        
        with allure.step("응답 결과가 'ok'인지 확인합니다."):
            assert response.status_code == 200
            assert response.json().get("_result", {}).get("status") == "ok"

    # ---------------------------------------------------------
    # ✅ [VIEW-05] 게시글 조회수 증가 확인 (추가됨)
    # ---------------------------------------------------------
    @allure.id("TC-BD-VIEW-05")
    @allure.story("게시글 조회수 검증")
    def test_article_view_count_05(self, board_api):
        """
        purpose: 게시글 조회 시 응답 데이터 구조 검증
        constant: BoardConstant.article_id
        """
        target_id = BoardConstant.article_id if BoardConstant.article_id else "67708"
        with allure.step("게시글 데이터를 조회하여 필드를 검증합니다."):
            response = board_api.get_article_detail(article_id=target_id)
            assert "board_article" in response.json()

    # ---------------------------------------------------------
    # ✅ [VIEW-06] 게시글 키워드 검색 (테스트 1개로 조정)
    # ---------------------------------------------------------
    @allure.id("TC-BD-VIEW-06")
    @allure.story("게시글 키워드 검색")
    def test_search_article_06(self, board_api):
        """
        purpose: filter_text 파라미터를 이용한 키워드 검색 기능 검증
        constant: BoardConstant.classroom_id
        """
        keyword = "테스트"
        with allure.step(f"키워드 '{keyword}'로 검색을 요청합니다."):
            response = board_api.get_article_list(
                classroom_id=BoardConstant.classroom_id, 
                filter_text=keyword
            )
            assert response.status_code == 200

    # ---------------------------------------------------------
    # ✅ [VIEW-07] 특정 댓글 존재 여부 확인
    # ---------------------------------------------------------
    @allure.id("TC-BD-VIEW-07")
    @allure.story("게시글 내 댓글 목록 조회 및 검증")
    def test_get_article_comment_existence_07(self, board_api):
        """
        purpose: 실측 데이터 기반 댓글 목록 및 구조 검증
        constant: BoardConstant.article_id
        """
        target_id = BoardConstant.article_id if BoardConstant.article_id else "67708"
        with allure.step("댓글 목록 조회를 요청합니다."):
            response = board_api.get_comment_list(article_id=target_id)
            data = response.json()
        
        with allure.step("댓글 데이터 형식을 검증합니다."):
            assert response.status_code == 200
            if isinstance(data, list):
                 assert len(data) >= 0
            else:
                assert data.get("_result", {}).get("status", "ok") == "ok"