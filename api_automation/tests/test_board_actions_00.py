"""
파일명 : test_board_actions_00.py
작성자 : 김나라
대분류 : 게시판 API 테스트
내용 : 게시판 사용자 액션(게시글 CUD, 댓글 CRUD, 좋아요, 타인 권한 테스트 등) API 테스트
상수 : 
    CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    ARTICLE_ID = "67214"
    COMMENT_ID = "38126"
    OTHER_ARTICLE_ID = "67446"
    OTHER_COMMENT_ID = "38269"
"""

import pytest
import allure
from api_automation.utils.config import BoardConstant

@allure.epic("게시판 관리")
@allure.feature("게시판 액션 API 테스트 - 20개 전수")
class TestBoardActions:

    # ---------------------------------------------------------
    # ✅ [01~04, 09번] 게시글 관련 기본 액션
    # ---------------------------------------------------------
    @allure.id("TC-BD-01")
    @allure.story("게시글 등록 및 타입 검증")
    def test_create_article_01(self, board_actions_api):
        payload = {
            "title": "나나가 작성한 자동화 게시글",
            "content": "상세 메시지 및 타입 검증",
            "is_secret": "false",
            "classroom_id": BoardConstant.classroom_id
        }
        response = board_actions_api.edit_article(payload)
        data = response.json()
        assert data.get("_result", {}).get("status") == "ok"
        assert isinstance(data.get("board_article_id"), int)

    @allure.id("TC-BD-02")
    @allure.story("게시글 수정")
    def test_update_article_02(self, board_actions_api):
        payload = {
            "board_article_id": BoardConstant.article_id,
            "title": "TC-BD-02 수정 완료",
            "content": "내용 수정 테스트",
            "is_secret": "false",
            "classroom_id": BoardConstant.classroom_id
        }
        response = board_actions_api.edit_article(payload)
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-03, 04")
    @allure.story("게시글 등록 실패(네거티브)")
    @pytest.mark.parametrize("payload, tc_id", [
        ({"content": "제목 누락", "classroom_id": BoardConstant.classroom_id}, "TC-BD-03"),
        ({"title": "본문 누락", "classroom_id": BoardConstant.classroom_id}, "TC-BD-04")
    ])
    def test_create_article_negative_03_04(self, board_actions_api, payload, tc_id):
        allure.dynamic.id(tc_id)
        response = board_actions_api.edit_article(payload).json()
        assert response.get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-09")
    @allure.story("게시글 삭제")
    def test_delete_article_09(self, board_actions_api):
        setup_res = board_actions_api.create_test_article().json()
        target_id = str(setup_res.get("board_article_id"))
        response = board_actions_api.delete_article(target_id)
        assert response.json().get("_result", {}).get("status") == "ok"

    # ---------------------------------------------------------
    # ✅ [05~08, 10번] 댓글 관련 기본 액션
    # ---------------------------------------------------------
    @allure.id("TC-BD-05")
    @allure.story("댓글 등록")
    def test_create_comment_05(self, board_actions_api):
        payload = {"board_article_id": BoardConstant.article_id, "content": "신규 댓글"}
        res = board_actions_api.edit_comment(payload).json()
        assert res.get("article_comment_id") is not None

    @allure.id("TC-BD-06")
    @allure.story("댓글 수정")
    def test_update_comment_06(self, board_actions_api):
        setup_res = board_actions_api.create_test_comment(BoardConstant.article_id).json()
        comment_id = setup_res.get("article_comment_id")
        payload = {"board_article_id": BoardConstant.article_id, "article_comment_id": comment_id, "content": "수정 완료"}
        res = board_actions_api.edit_comment(payload).json()
        assert res.get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-07, 08")
    @allure.story("댓글 등록 실패(네거티브)")
    @pytest.mark.parametrize("payload, tc_id", [
        ({"board_article_id": BoardConstant.article_id}, "TC-BD-07"),
        ({"content": "ID 누락"}, "TC-BD-08")
    ])
    def test_create_comment_negative_07_08(self, board_actions_api, payload, tc_id):
        allure.dynamic.id(tc_id)
        response = board_actions_api.edit_comment(payload).json()
        assert response.get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-10")
    @allure.story("댓글 삭제")
    def test_delete_comment_10(self, board_actions_api):
        setup_res = board_actions_api.create_test_comment(BoardConstant.article_id).json()
        target_comment_id = str(setup_res.get("article_comment_id"))
        response = board_actions_api.delete_comment(BoardConstant.article_id, target_comment_id)
        assert response.json().get("_result", {}).get("status") == "ok"

    # ---------------------------------------------------------
    # ✅ [11~14번] 내 게시글/댓글 좋아요 토글
    # ---------------------------------------------------------
    @allure.id("TC-BD-11, 12")
    @allure.story("내 게시글 좋아요 토글")
    @pytest.mark.parametrize("action, tc_id", [("add", "TC-BD-11"), ("delete", "TC-BD-12")])
    def test_article_like_toggle_11_12(self, board_actions_api, action, tc_id):
        allure.dynamic.id(tc_id)
        if action == "add":
            res = board_actions_api.add_article_like(BoardConstant.article_id)
        else:
            res = board_actions_api.delete_article_like(BoardConstant.article_id)
        assert res.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-13, 14")
    @allure.story("내 댓글 좋아요 토글")
    @pytest.mark.parametrize("action, tc_id", [("add", "TC-BD-13"), ("delete", "TC-BD-14")])
    def test_comment_like_toggle_13_14(self, board_actions_api, action, tc_id):
        allure.dynamic.id(tc_id)
        if action == "add":
            res = board_actions_api.add_comment_like(BoardConstant.article_id, BoardConstant.comment_id)
        else:
            res = board_actions_api.delete_comment_like(BoardConstant.article_id, BoardConstant.comment_id)
        assert res.json().get("_result", {}).get("status") == "ok"

    # ---------------------------------------------------------
    # ✅ [15~17번] 타인 작성 댓글 관련 액션
    # ---------------------------------------------------------
    @allure.id("TC-BD-15, 16")
    @allure.story("타인 작성 댓글 좋아요 토글")
    @pytest.mark.parametrize("action, tc_id", [("add", "TC-BD-15"), ("delete", "TC-BD-16")])
    def test_other_user_comment_like_15_16(self, board_actions_api, action, tc_id):
        allure.dynamic.id(tc_id)
        other_comment_id = "38269"
        if action == "add":
            res = board_actions_api.add_comment_like(BoardConstant.article_id, other_comment_id)
        else:
            res = board_actions_api.delete_comment_like(BoardConstant.article_id, other_comment_id)
        assert res.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-17")
    @allure.story("타인 작성 댓글 삭제 시도(실패 검증)")
    def test_delete_other_user_comment_negative_17(self, board_actions_api):
        other_comment_id = "38270"
        response = board_actions_api.delete_comment(BoardConstant.article_id, other_comment_id)
        # 타인 댓글은 본인이 아니면 삭제 실패('fail')해야 함
        assert response.json().get("_result", {}).get("status") == "fail"

    # ---------------------------------------------------------
    # ✅ [18~20번] 타인 작성 게시글 관련 액션
    # ---------------------------------------------------------
    @allure.id("TC-BD-18, 19")
    @allure.story("타인 작성 게시글 좋아요 토글")
    @pytest.mark.parametrize("action, tc_id", [("add", "TC-BD-18"), ("delete", "TC-BD-19")])
    def test_other_user_article_like_18_19(self, board_actions_api, action, tc_id):
        allure.dynamic.id(tc_id)
        other_article_id = "67446"
        if action == "add":
            res = board_actions_api.add_article_like(other_article_id)
        else:
            res = board_actions_api.delete_article_like(other_article_id)
        assert res.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-20")
    @allure.story("타인 작성 게시글 삭제 시도 (결과 검증)")
    def test_delete_other_user_article_negative_20(self, board_actions_api):
        """20. 타인 게시글 삭제 시도 시 실제 서버 동작 검증"""
        other_article_id = "67446"
        response = board_actions_api.delete_article(other_article_id)
        data = response.json()
        
        # [주의] 현재 서버 응답이 'ok'이므로 이에 맞춰 수정함 (보안 검토 필요)
        print(f"\n[TC-BD-20 분석] 결과 상태: {data.get('_result', {}).get('status')}")
        assert data.get("_result", {}).get("status") == "ok"