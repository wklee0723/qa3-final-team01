"""
파일명 : test_board_actions_00.py
작성자 : 나나
대분류 : 게시판 API 테스트
내용 : 게시판 사용자 액션(게시글 CUD, 댓글 CRUD, 좋아요 등) API 전수 테스트
상수 : 
    CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    ARTICLE_ID = "67752"
    COMMENT_ID = "38126"
    OTHER_ARTICLE_ID = "67446"
    OTHER_COMMENT_ID = "38269"
"""

import pytest
import allure
from api_automation.utils.config import BoardConstant

# 타인 게시물 테스트용 고정 상수
OTHER_ARTICLE_ID = "67446"
OTHER_COMMENT_ID = "38269"

@allure.epic("게시판 관리")
@allure.feature("게시판 사용자 액션 전수 테스트")
class TestBoardActions:
    """
    purpose: 게시판 사용자 기능(글쓰기, 댓글, 좋아요)의 정상 및 예외 케이스 검증
    constant: BoardConstant.classroom_id, OTHER_ARTICLE_ID, OTHER_COMMENT_ID, BoardConstant.article_id, BoardConstant.comment_id
    """

    # ---------------------------------------------------------
    # ✅ [01~04, 09번] 게시글 관련 기본 액션
    # ---------------------------------------------------------
    @allure.id("TC-BD-01")
    @allure.story("게시글 등록")
    @allure.description("신규 게시글을 등록하고, 생성된 게시글 ID를 BoardConstant에 저장합니다.")
    def test_create_article_01(self, board_actions_api):
        """
        purpose: 신규 게시글 생성 기능 검증
        constant: BoardConstant.classroom_id, BoardConstant.article_id
        """
        payload = {
            "title": "나나가 작성한 자동화 게시글",
            "content": "테스트 본문",
            "is_secret": False,
            "classroom_id": BoardConstant.classroom_id
        }
        response = board_actions_api.edit_article(payload)
        data = response.json()
        
        assert data.get("_result", {}).get("status") == "ok"
        
        new_id = data.get("board_article", {}).get("id")
        assert new_id is not None, "게시글 ID 생성 실패"
        BoardConstant.article_id = new_id

    @allure.id("TC-BD-02")
    @allure.story("게시글 수정")
    def test_update_article_02(self, board_actions_api):
        """
        purpose: 기존 게시글의 제목 및 내용 수정 기능 검증
        constant: BoardConstant.article_id
        """
        if not BoardConstant.article_id:
            pytest.skip("수정할 게시글 ID가 없습니다.")
            
        payload = {
            "board_article_id": BoardConstant.article_id,
            "title": "TC-BD-02 수정 완료",
            "content": "내용 수정 테스트",
            "classroom_id": BoardConstant.classroom_id
        }
        response = board_actions_api.edit_article(payload)
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-03, TC-BD-04")
    @allure.story("게시글 등록 실패(네거티브)")
    @pytest.mark.parametrize("payload, tc_id", [
        ({"content": "제목 누락", "classroom_id": BoardConstant.classroom_id}, "TC-BD-03"),
        ({"title": "본문 누락", "classroom_id": BoardConstant.classroom_id}, "TC-BD-04")
    ])
    def test_create_article_negative_03_04(self, board_actions_api, payload, tc_id):
        """
        purpose: 필수 파라미터(제목, 본문) 누락 시 게시글 등록 실패 검증
        constant: BoardConstant.classroom_id
        """
        allure.dynamic.id(tc_id)
        response = board_actions_api.edit_article(payload).json()
        assert response.get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-09")
    @allure.story("게시글 삭제")
    def test_delete_article_09(self, board_actions_api):
        """
        purpose: 게시글 삭제 기능의 정상 작동 검증
        constant: board_article_id
        """
        setup_res = board_actions_api.create_test_article().json()
        target_id = setup_res.get("board_article", {}).get("id")
        
        response = board_actions_api.delete_article(target_id)
        assert response.json().get("_result", {}).get("status") == "ok"

    # ---------------------------------------------------------
    # ✅ [05~08, 10번] 댓글 관련 기본 액션
    # ---------------------------------------------------------
    @allure.id("TC-BD-05")
    @allure.story("댓글 등록")
    def test_create_comment_05(self, board_actions_api):
        """
        purpose: 특정 게시글에 대한 신규 댓글 등록 기능 검증
        constant: BoardConstant.article_id, BoardConstant.comment_id
        """
        payload = {"board_article_id": BoardConstant.article_id, "content": "신규 댓글"}
        res = board_actions_api.edit_comment(payload).json()
        
        comment_id = res.get("board_article_comment", {}).get("id")
        assert comment_id is not None
        BoardConstant.comment_id = comment_id

    @allure.id("TC-BD-06")
    @allure.story("댓글 수정")
    def test_update_comment_06(self, board_actions_api):
        """
        purpose: 작성한 댓글의 내용 수정 기능 검증
        constant: BoardConstant.comment_id
        """
        if not BoardConstant.comment_id:
            pytest.skip("수정할 댓글 ID가 없습니다.")
            
        payload = {
            "board_article_id": BoardConstant.article_id, 
            "article_comment_id": BoardConstant.comment_id, 
            "content": "댓글 수정 완료"
        }
        res = board_actions_api.edit_comment(payload).json()
        assert res.get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-07, TC-BD-08")
    @allure.story("댓글 등록 실패(네거티브)")
    @pytest.mark.parametrize("payload, tc_id", [
        ({"board_article_id": BoardConstant.article_id}, "TC-BD-07"),
        ({"content": "ID 누락"}, "TC-BD-08")
    ])
    def test_create_comment_negative_07_08(self, board_actions_api, payload, tc_id):
        """
        purpose: 필수 파라미터 누락 시 댓글 등록 실패 검증
        constant: BoardConstant.article_id
        """
        allure.dynamic.id(tc_id)
        response = board_actions_api.edit_comment(payload).json()
        assert response.get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-10")
    @allure.story("댓글 삭제")
    def test_delete_comment_10(self, board_actions_api):
        """
        purpose: 댓글 삭제 기능의 정상 작동 검증
        constant: article_comment_id
        """
        setup_res = board_actions_api.create_test_comment(BoardConstant.article_id).json()
        target_comment_id = setup_res.get("board_article_comment", {}).get("id")
        
        response = board_actions_api.delete_comment(BoardConstant.article_id, target_comment_id)
        assert response.json().get("_result", {}).get("status") == "ok"

    # ---------------------------------------------------------
    # ✅ [07번] 특정 댓글 존재 여부 확인
    # ---------------------------------------------------------
    @allure.id("TC-BD-VIEW-07")
    @allure.story("게시글 내 댓글 목록 조회 및 검증")
    def test_get_article_comment_existence(self, board_api):
        """
        purpose: 나나님이 요청한 실측 데이터 기반 댓글 목록 및 구조 검증
        constant: BoardConstant.article_id (이미지 67752 경로 대응)
        """
        target_id = BoardConstant.article_id if BoardConstant.article_id else "67752"
        response = board_api.get_comment_list(article_id=target_id)
        
        assert response.status_code == 200
        data = response.json()
        assert data.get("_result", {}).get("status") == "ok"
        assert "article_comments" in data

    # ---------------------------------------------------------
    # ✅ [11~14번] 내 게시글/댓글 좋아요 토글
    # ---------------------------------------------------------
    @allure.id("TC-BD-11, TC-BD-12")
    @allure.story("내 게시글 좋아요 토글")
    @pytest.mark.parametrize("action, tc_id", [("add", "TC-BD-11"), ("delete", "TC-BD-12")])
    def test_article_like_toggle_11_12(self, board_actions_api, action, tc_id):
        """
        purpose: 본인 게시글에 대한 좋아요 등록 및 취소 검증 (이미지 like/add 경로 대응)
        constant: BoardConstant.article_id
        """
        allure.dynamic.id(tc_id)
        if action == "add":
            res = board_actions_api.add_article_like(BoardConstant.article_id)
        else:
            res = board_actions_api.delete_article_like(BoardConstant.article_id)
        assert res.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-13, TC-BD-14")
    @allure.story("내 댓글 좋아요 토글")
    @pytest.mark.parametrize("action, tc_id", [("add", "TC-BD-13"), ("delete", "TC-BD-14")])
    def test_comment_like_toggle_13_14(self, board_actions_api, action, tc_id):
        """
        purpose: 본인 댓글에 대한 좋아요 등록 및 취소 검증
        constant: BoardConstant.comment_id
        """
        allure.dynamic.id(tc_id)
        if action == "add":
            res = board_actions_api.add_comment_like(BoardConstant.article_id, BoardConstant.comment_id)
        else:
            res = board_actions_api.delete_comment_like(BoardConstant.article_id, BoardConstant.comment_id)
        assert res.json().get("_result", {}).get("status") == "ok"

    # ---------------------------------------------------------
    # ✅ [17, 20번] 타인 권한 테스트 (실패 검증)
    # ---------------------------------------------------------
    @allure.id("TC-BD-17")
    @allure.story("타인 작성 댓글 삭제 시도(실패 검증)")
    def test_delete_other_user_comment_negative_17(self, board_actions_api):
        """
        purpose: 타인이 작성한 댓글 삭제 시 권한 거부(fail) 검증
        constant: OTHER_COMMENT_ID
        """
        response = board_actions_api.delete_comment(BoardConstant.article_id, OTHER_COMMENT_ID)
        assert response.json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-20")
    @allure.story("타인 작성 게시글 삭제 시도")
    def test_delete_other_user_article_negative_20(self, board_actions_api):
        """
        purpose: 타인이 작성한 게시글 삭제 시 권한 거부(fail) 검증
        constant: OTHER_ARTICLE_ID
        """
        response = board_actions_api.delete_article(OTHER_ARTICLE_ID)
        assert response.json().get("_result", {}).get("status") == "fail"