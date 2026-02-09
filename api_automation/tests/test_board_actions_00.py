"""
파일명 : test_board_actions_00.py
작성자 : 나나
대분류 : 게시판 API 테스트
내용 : 게시판 사용자 액션(게시글 CUD, 댓글 CRUD, 좋아요 등) API 테스트
상수 : 
    CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    ARTICLE_ID = "67214"
    COMMENT_ID = "38126"
"""

import pytest
import allure
from api_automation.utils.config import BoardConstant

@allure.epic("게시판 관리")
@allure.feature("게시판 API 테스트 - 14개 전수 복구")
class TestBoardActions:

    # --- [게시글 관련: TC-BD-01 ~ 04, 09] ---
    @allure.id("TC-BD-01")
    @allure.story("게시글 등록 및 타입 검증")
    def test_create_article_01(self, board_actions_api):
        payload = {
            "title": "유코치님 가이드 준수 등록",
            "content": "상세 메시지 및 타입 검증 추가",
            "is_secret": "false",
            "classroom_id": BoardConstant.classroom_id
        }
        response = board_actions_api.edit_article(payload)
        data = response.json()
        status = data.get("_result", {}).get("status")
        assert status == "ok", f"등록 실패 메시지: {data.get('_result', {}).get('message')}"
        assert isinstance(data.get("board_article_id"), int), "ID는 숫자형이어야 합니다."

    @allure.id("TC-BD-02")
    @allure.story("게시글 수정")
    def test_update_article_02(self, board_actions_api):
        payload = {
            "board_article_id": BoardConstant.article_id,
            "title": "TC-BD-02 수정 완료",
            "content": "상수 활용 수정",
            "is_secret": "false",
            "classroom_id": BoardConstant.classroom_id
        }
        response = board_actions_api.edit_article(payload)
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-03, 04")
    @allure.story("게시글 등록 실패(네거티브) 검증")
    @pytest.mark.parametrize("payload, expected_keyword, reason, tc_id", [
        ({"content": "제목 누락", "classroom_id": BoardConstant.classroom_id}, "제목", "제목 없음", "TC-BD-03"),
        ({"title": "본문 누락", "classroom_id": BoardConstant.classroom_id}, "내용", "본문 없음", "TC-BD-04")
    ])
    def test_create_article_negative_03_04(self, board_actions_api, payload, expected_keyword, reason, tc_id):
        allure.dynamic.id(tc_id)
        response = board_actions_api.edit_article(payload).json()
        print(f"\n[{tc_id} 분석] {reason} | 서버 응답: {response.get('_result', {}).get('message')}")
        assert response.get("_result", {}).get("status") == "fail"

    @allure.id("TC-BD-09")
    @allure.story("게시글 삭제")
    def test_delete_article_09(self, board_actions_api):
        setup_res = board_actions_api.create_test_article().json()
        target_id = str(setup_res.get("board_article_id"))
        response = board_actions_api.delete_article(target_id)
        assert response.json().get("_result", {}).get("status") == "ok"

    # --- [댓글 관련: TC-BD-05 ~ 08, 10] ---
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
    @allure.story("댓글 등록 실패(네거티브) 검증")
    @pytest.mark.parametrize("payload, reason, tc_id", [
        ({"board_article_id": BoardConstant.article_id}, "내용 누락", "TC-BD-07"),
        ({"content": "ID 누락"}, "게시글 ID 누락", "TC-BD-08")
    ])
    def test_create_comment_negative_07_08(self, board_actions_api, payload, reason, tc_id):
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

    # --- [좋아요 토글 관련: TC-BD-11 ~ 14 (사라졌던 구간)] ---
    @allure.id("TC-BD-11, 12")
    @allure.story("게시글 좋아요 토글")
    @pytest.mark.parametrize("action, tc_id", [("add", "TC-BD-11"), ("delete", "TC-BD-12")])
    def test_article_like_toggle_11_12(self, board_actions_api, action, tc_id):
        allure.dynamic.id(tc_id)
        if action == "add":
            res = board_actions_api.add_article_like(BoardConstant.article_id)
        else:
            res = board_actions_api.delete_article_like(BoardConstant.article_id)
        assert res.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-13, 14")
    @allure.story("댓글 좋아요 토글")
    @pytest.mark.parametrize("action, tc_id", [("add", "TC-BD-13"), ("delete", "TC-BD-14")])
    def test_comment_like_toggle_13_14(self, board_actions_api, action, tc_id):
        allure.dynamic.id(tc_id)
        if action == "add":
            res = board_actions_api.add_comment_like(BoardConstant.article_id, BoardConstant.comment_id)
        else:
            res = board_actions_api.delete_comment_like(BoardConstant.article_id, BoardConstant.comment_id)
        assert res.json().get("_result", {}).get("status") == "ok"