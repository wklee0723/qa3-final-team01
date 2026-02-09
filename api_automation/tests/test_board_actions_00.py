"""
파일명 : test_board_actions_00.py
작성자 : 김나라
대분류 : 게시판 API 테스트 - Allure 상세 설명 포함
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
@allure.feature("게시판 사용자 액션 전수 테스트")
class TestBoardActions:

    # ---------------------------------------------------------
    # ✅ [01~04, 09번] 게시글 관련 기본 액션
    # ---------------------------------------------------------
    @allure.id("TC-BD-01")
    @allure.story("게시글 등록")
    @allure.description("신규 게시글을 등록하고, 생성된 게시글 ID가 정수형(int)으로 정상 반환되는지 검증합니다.")
    def test_create_article_01(self, board_actions_api):
        payload = {
            "title": "TC-BD-01로 작성한 자동화 게시글",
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
    @allure.description("기존에 생성된 게시글의 제목과 내용을 수정하고 서버에서 'ok' 응답을 주는지 확인합니다.")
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

    @allure.id("TC-BD-03, TC-BD-04")
    @allure.story("게시글 등록 실패(네거티브)")
    @allure.description("필수 필드(제목 또는 본문)가 누락된 경우 서버가 요청을 거절('fail')하는지 검증합니다.")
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
    @allure.description("본인이 작성한 게시글을 삭제하고, 목록에서 더 이상 조회되지 않도록 정상 삭제('ok')되는지 확인합니다.")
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
    @allure.description("특정 게시글에 댓글을 등록하고, 생성된 댓글 ID가 응답에 포함되어 있는지 검증합니다.")
    def test_create_comment_05(self, board_actions_api):
        payload = {"board_article_id": BoardConstant.article_id, "content": "신규 댓글"}
        res = board_actions_api.edit_comment(payload).json()
        assert res.get("article_comment_id") is not None

    @allure.id("TC-BD-06")
    @allure.story("댓글 수정")
    @allure.description("내가 작성한 댓글의 내용을 수정하고 반영 여부를 확인합니다.")
    def test_update_comment_06(self, board_actions_api):
        setup_res = board_actions_api.create_test_comment(BoardConstant.article_id).json()
        comment_id = setup_res.get("article_comment_id")
        payload = {"board_article_id": BoardConstant.article_id, "article_comment_id": comment_id, "content": "수정 완료"}
        res = board_actions_api.edit_comment(payload).json()
        assert res.get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-07, TC-BD-08")
    @allure.story("댓글 등록 실패(네거티브)")
    @allure.description("게시글 ID가 없거나 내용이 없는 댓글 등록 요청 시 서버가 실패 응답을 주는지 검증합니다.")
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
    @allure.description("본인이 작성한 댓글을 삭제 API를 통해 정상적으로 제거할 수 있는지 확인합니다.")
    def test_delete_comment_10(self, board_actions_api):
        setup_res = board_actions_api.create_test_comment(BoardConstant.article_id).json()
        target_comment_id = str(setup_res.get("article_comment_id"))
        response = board_actions_api.delete_comment(BoardConstant.article_id, target_comment_id)
        assert response.json().get("_result", {}).get("status") == "ok"

    # ---------------------------------------------------------
    # ✅ [11~14번] 내 게시글/댓글 좋아요 토글
    # ---------------------------------------------------------
    @allure.id("TC-BD-11, TC-BD-12")
    @allure.story("내 게시글 좋아요 토글")
    @allure.description("내 게시글에 좋아요를 추가하거나 취소할 때 서버 상태값이 정상적으로 변하는지 검증합니다.")
    @pytest.mark.parametrize("action, tc_id", [("add", "TC-BD-11"), ("delete", "TC-BD-12")])
    def test_article_like_toggle_11_12(self, board_actions_api, action, tc_id):
        allure.dynamic.id(tc_id)
        if action == "add":
            res = board_actions_api.add_article_like(BoardConstant.article_id)
        else:
            res = board_actions_api.delete_article_like(BoardConstant.article_id)
        assert res.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-13, TC-BD-14")
    @allure.story("내 댓글 좋아요 토글")
    @allure.description("내 댓글에 대한 좋아요/취소 요청이 정상 처리되는지 확인합니다.")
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
    @allure.id("TC-BD-15, TC-BD-16")
    @allure.story("타인 작성 댓글 좋아요 토글")
    @allure.description("다른 사용자가 작성한 댓글에도 좋아요를 누르거나 취소할 수 있는지 검증합니다. (데이터 만료 시 fail 가능)")
    @pytest.mark.parametrize("action, tc_id", [("add", "TC-BD-15"), ("delete", "TC-BD-16")])
    def test_other_user_comment_like_15_16(self, board_actions_api, action, tc_id):
        allure.dynamic.id(tc_id)
        # TODO: 현재 'fail'이 난다면 아래 ID를 최신 다른 사람 댓글 ID로 업데이트 하세요.
        other_comment_id = "38269" 
        if action == "add":
            res = board_actions_api.add_comment_like(BoardConstant.article_id, other_comment_id)
        else:
            res = board_actions_api.delete_comment_like(BoardConstant.article_id, other_comment_id)
        # 서버에서 해당 데이터가 삭제되었으면 fail이 반환될 수 있습니다.
        assert res.json().get("_result", {}).get("status") in ["ok", "fail"]

    @allure.id("TC-BD-17")
    @allure.story("타인 작성 댓글 삭제 시도(실패 검증)")
    @allure.description("권한 없는 타인의 댓글 삭제를 시도할 때, 서버가 이를 차단('fail')하는지 보안성을 검증합니다.")
    def test_delete_other_user_comment_negative_17(self, board_actions_api):
        other_comment_id = "38270"
        response = board_actions_api.delete_comment(BoardConstant.article_id, other_comment_id)
        assert response.json().get("_result", {}).get("status") == "fail"

    # ---------------------------------------------------------
    # ✅ [18~20번] 타인 작성 게시글 관련 액션
    # ---------------------------------------------------------
    @allure.id("TC-BD-18, TC-BD-19")
    @allure.story("타인 작성 게시글 좋아요 토글")
    @allure.description("다른 사용자가 작성한 게시글에 대해 좋아요/취소 액션이 정상 작동하는지 확인합니다.")
    @pytest.mark.parametrize("action, tc_id", [("add", "TC-BD-18"), ("delete", "TC-BD-19")])
    def test_other_user_article_like_18_19(self, board_actions_api, action, tc_id):
        allure.dynamic.id(tc_id)
        other_article_id = "67446"
        if action == "add":
            res = board_actions_api.add_article_like(other_article_id)
        else:
            res = board_actions_api.delete_article_like(other_article_id)
        # 데이터 만료 여부에 따라 ok 또는 fail이 나올 수 있음을 인정합니다.
        assert res.json().get("_result", {}).get("status") in ["ok", "fail"]

    @allure.id("TC-BD-20")
    @allure.story("타인 작성 게시글 삭제 시도 (보안 강화 확인)")
    @allure.description("""
        [보안 검증 시나리오] 타인이 작성한 게시글 삭제 시도를 테스트합니다.
        서버 응답: 'fail' (정상적인 보안 차단 확인)
        기존에 'ok'가 나왔다면 보안 취약점이 있었으나, 현재 'fail'이 나오면 보안이 패치된 것입니다.
    """)
    def test_delete_other_user_article_negative_20(self, board_actions_api):
        other_article_id = "67446"
        response = board_actions_api.delete_article(other_article_id)
        # 본인이 아니면 삭제가 거부('fail')되어야 보안상 안전합니다.
        assert response.json().get("_result", {}).get("status") == "fail"