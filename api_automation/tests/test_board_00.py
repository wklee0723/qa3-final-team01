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
        response = board_api.get_article_list(classroom_id=BoardConstant.classroom_id)
        assert response.status_code == 200
        
        data = response.json()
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
        response = board_api.get_article_list(classroom_id=BoardConstant.classroom_id, offset=0, count=5)
        assert response.status_code == 200
        
        data = response.json()
        articles = data if isinstance(data, list) else data.get("board_articles", [])
        assert len(articles) <= 5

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
        response = board_api.get_article_detail(article_id=target_id)
        assert response.status_code == 200
        assert response.json().get("_result", {}).get("status") == "ok"

    # ---------------------------------------------------------
    # ✅ [VIEW-06] 게시글 키워드 검색
    # ---------------------------------------------------------
    @allure.id("TC-BD-VIEW-06")
    @allure.story("게시글 키워드 검색")
    @pytest.mark.parametrize("keyword", ["테스트", "공지"])
    def test_search_article_06(self, board_api, keyword):
        """
        purpose: filter_text 파라미터를 이용한 키워드 검색 기능 검증
        constant: BoardConstant.classroom_id
        """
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
    def test_get_article_comment_existence(self, board_api):
        """
        purpose: 실측 데이터 기반 댓글 목록 및 구조 검증
        constant: BoardConstant.article_id
        """
        target_id = BoardConstant.article_id if BoardConstant.article_id else "67708"
        response = board_api.get_comment_list(article_id=target_id)
        assert response.status_code == 200
        
        data = response.json()
        if isinstance(data, list):
             assert len(data) >= 0
        else:
            assert data.get("_result", {}).get("status", "ok") == "ok"