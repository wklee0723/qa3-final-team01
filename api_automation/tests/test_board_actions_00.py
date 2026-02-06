"""
파일명 : test_board_actions_00.py
작성자 : 나나
대분류 : 게시판 API 테스트
내용 : 게시판 사용자 액션(게시글 CUD, 댓글 CRUD, 좋아요/ 좋아요 취소 , 정상/엣지) API 테스트 코드
상수 : 
    CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    ARTICLE_ID = "67214"
    COMMENT_ID = "38126"
"""

import pytest
import allure
from api_automation.utils.config import BoardConstant

@allure.epic("게시판 관리")
@allure.feature("게시판 API 테스트 - 유코치님 피드백 반영")
class TestBoardActions:

    # --- [게시글 관련 테스트: 01~04] ---

    @allure.id("TC-BD-01")
    @allure.story("게시글 등록 및 타입 검증")
    def test_create_article(self, board_actions_api):
        payload = {
            "title": "유코치님 가이드 준수 등록",
            "content": "상세 메시지 및 타입 검증 추가",
            "is_secret": "false",
            "classroom_id": BoardConstant.classroom_id
        }
        response = board_actions_api.edit_article(payload)
        data = response.json()
        
        status = data.get("_result", {}).get("status")
        msg = data.get("_result", {}).get("message", "성공")
        assert status == "ok", f"게시글 등록 실패! 서버 응답: {msg}"
        assert isinstance(data.get("board_article_id"), int), "ID가 숫자형(int)이어야 합니다."

    @allure.id("TC-BD-02")
    @allure.story("게시글 수정")
    def test_update_article(self, board_actions_api):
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
    @allure.story("게시글 등록 실패(네거티브) - 예외 처리 강화")
    @pytest.mark.parametrize("payload, expected_keyword, reason", [
        ({"content": "제목 누락", "classroom_id": BoardConstant.classroom_id}, "제목", "제목 없음"),
        ({"title": "본문 누락", "classroom_id": BoardConstant.classroom_id}, "내용", "본문 없음")
    ])
    def test_create_article_negative(self, board_actions_api, payload, expected_keyword, reason):
        response = board_actions_api.edit_article(payload).json()
        error_msg = response.get("_result", {}).get("message")
        
        print(f"\n[실패 원인 분석] {reason} | 서버 응답 메시지: {error_msg}")
        assert response.get("_result", {}).get("status") == "fail"
        
        if error_msg:
            assert expected_keyword in error_msg
        else:
            print(f"⚠️ 경고: 서버가 {reason} 상황에서 에러 메시지를 반환하지 않았습니다.")

    # --- [댓글 관련 테스트: 05~08] ---

    @allure.id("TC-BD-05, 06")
    @allure.story("댓글 생명주기 검증")
    def test_comment_lifecycle(self, board_actions_api):
        payload_add = {"board_article_id": BoardConstant.article_id, "content": "신규 댓글"}
        res_add = board_actions_api.edit_comment(payload_add).json()
        comment_id = res_add.get("article_comment_id")
        assert comment_id is not None, f"댓글 등록 실패! 메시지: {res_add.get('_result', {}).get('message')}"

        payload_edit = {"board_article_id": BoardConstant.article_id, "article_comment_id": comment_id, "content": "수정 완료"}
        res_edit = board_actions_api.edit_comment(payload_edit).json()
        assert res_edit.get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-07, 08")
    @allure.story("댓글 등록 실패(네거티브) - 원인 분석")
    @pytest.mark.parametrize("payload, reason", [
        ({"board_article_id": BoardConstant.article_id}, "내용 누락"),
        ({"content": "ID 누락"}, "게시글 ID 누락")
    ])
    def test_add_comment_negative(self, board_actions_api, payload, reason):
        response = board_actions_api.edit_comment(payload).json()
        error_msg = response.get("_result", {}).get("message", "메시지 없음")
        print(f"\n[댓글 실패 분석] {reason} | 서버 응답: {error_msg}")
        assert response.get("_result", {}).get("status") == "fail"

    # --- [삭제 관련 테스트: 09, 10] (개별 함수로 분리) ---

    @allure.id("TC-BD-09")
    @allure.story("게시글 삭제")
    def test_delete_article(self, board_actions_api):
        setup_res = board_actions_api.create_test_article().json()
        target_id = str(setup_res.get("board_article_id"))
        response = board_actions_api.delete_article(target_id)
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-10")
    @allure.story("댓글 삭제")
    def test_delete_comment(self, board_actions_api):
        setup_res = board_actions_api.create_test_comment(BoardConstant.article_id).json()
        target_comment_id = str(setup_res.get("article_comment_id"))
        response = board_actions_api.delete_comment(BoardConstant.article_id, target_comment_id)
        assert response.json().get("_result", {}).get("status") == "ok"

    # --- [좋아요 관련 테스트: 11~14] ---

    @allure.id("TC-BD-11, 12")
    @allure.story("게시글 좋아요 토글")
    @pytest.mark.parametrize("action", ["add", "delete"])
    def test_article_like_toggle(self, board_actions_api, action):
        if action == "add":
            res = board_actions_api.add_article_like(BoardConstant.article_id)
        else:
            res = board_actions_api.delete_article_like(BoardConstant.article_id)
        assert res.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-13, 14")
    @allure.story("댓글 좋아요 토글")
    @pytest.mark.parametrize("action", ["add", "delete"])
    def test_comment_like_toggle(self, board_actions_api, action):
        if action == "add":
            res = board_actions_api.add_comment_like(BoardConstant.article_id, BoardConstant.comment_id)
        else:
            res = board_actions_api.delete_comment_like(BoardConstant.article_id, BoardConstant.comment_id)
        assert res.json().get("_result", {}).get("status") == "ok"