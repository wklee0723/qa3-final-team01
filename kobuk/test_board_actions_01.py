
"""
파일명: test_board_actions_00.py
작성자: 김나라
작성일: 26/2/5
대분류: 게시판 페이지
목적: 게시판 접속 & 게시글 조회하는 API 테스트 진행


테스트 범위:
- 정상케이스 (서버응답, 필수필드 확인, 타입검증, learning_progress & fullname 값 검증)
- 예외케이스 ()
"""


import pytest
import allure
from api_automation.apis.board_actions_api import BoardActionsApi

@pytest.fixture
def board_actions_api(api_client):
    """Board Actions API 사용을 위한 fixture"""
    return BoardActionsApi(api_client)

@allure.feature("게시판 API - 사용자 액션 통합 테스트")
class TestBoardActions:

    # ======= [1 & 2번] 게시글 등록 및 수정 (파라미터화 적용) =======
    @allure.id("TC-BD-01/02")
    @allure.story("게시글 등록 및 수정")
    @pytest.mark.parametrize("test_id, title, content, article_id", [
        ("TC-BD-01", "신규 등록 제목", "자동화 테스트 내용", None), # 등록
        ("TC-BD-02", "수정된 제목", "수정된 내용입니다.", "67214")     # 수정
    ])
    def test_edit_article(self, board_actions_api, test_id, title, content, article_id):
        """정상 케이스: 게시글 생성 및 수정 시 응답 규격과 status_code 검증"""
        payload = {
            "title": title,
            "content": content,
            "is_secret": "false",
            "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
        }
        if article_id:
            payload["board_article_id"] = article_id

        with allure.step(f"{test_id} 실행: {title}"):
            response = board_actions_api.edit_article(payload)
            assert response.status_code == 200
            
            data = response.json()
            # 필수 필드 및 타입 검증 
            assert "_result" in data
            assert data.get("_result", {}).get("status") == "ok"
            assert isinstance(data.get("board_article"), dict)

    # ======= [3 & 4번] 게시글 좋아요 (파라미터화 적용) =======
    @allure.id("TC-BD-03/04")
    @allure.story("게시글 좋아요 토글")
    @pytest.mark.parametrize("test_id, action", [
        ("TC-BD-03", "add"),
        ("TC-BD-04", "delete")
    ])
    def test_article_like_toggle(self, board_actions_api, test_id, action):
        article_id = "67214"
        with allure.step(f"{test_id} 실행: 좋아요 {action}"):
            if action == "add":
                response = board_actions_api.add_article_like(article_id)
            else:
                response = board_actions_api.delete_article_like("67213")
            
            assert response.status_code == 200
            assert response.json().get("_result", {}).get("status") == "ok"

    # ======= [5 & 6번] 댓글 작성 및 수정 (파라미터화 적용) =======
    @allure.id("TC-BD-05/06")
    @allure.story("댓글 작성 및 수정")
    @pytest.mark.parametrize("test_id, comment_id, content", [
        ("TC-BD-05", None, "신규 댓글 작성"),
        ("TC-BD-06", "38126", "댓글 내용 수정")
    ])
    def test_edit_comment(self, board_actions_api, test_id, comment_id, content):
        payload = {"board_article_id": "67214", "content": content}
        if comment_id:
            payload["article_comment_id"] = comment_id

        with allure.step(f"{test_id} 실행: {content}"):
            response = board_actions_api.edit_comment(payload)
            assert response.status_code == 200
            
            data = response.json()
            assert data.get("_result", {}).get("status") == "ok"
            # 타입 검증
            assert isinstance(data.get("board_article_comment"), dict)

    # ======= [7 & 8번] 댓글 좋아요 =======
    @allure.id("TC-BD-07/08")
    @allure.story("댓글 좋아요 토글")
    @pytest.mark.parametrize("test_id, action, comment_id", [
        ("TC-BD-07", "add", "38127"),
        ("TC-BD-08", "delete", "38128")
    ])
    def test_comment_like_toggle(self, board_actions_api, test_id, action, comment_id):
        article_id = "67214"
        with allure.step(f"{test_id} 실행: 댓글 {comment_id} 좋아요 {action}"):
            if action == "add":
                response = board_actions_api.add_comment_like(article_id, comment_id)
            else:
                response = board_actions_api.delete_comment_like(article_id, comment_id)
            
            assert response.status_code == 200
            assert response.json().get("_result", {}).get("status") == "ok"

    # ======= [9번] 게시글 삭제 =======
    @allure.id("TC-BD-09")
    @allure.story("게시글 삭제")
    def test_delete_article(self, board_actions_api):
        article_id = "67203"
        with allure.step(f"TC-BD-09: 게시글 {article_id} 삭제"):
            response = board_actions_api.delete_article(article_id)
            assert response.status_code == 200
            
            data = response.json()
            assert data.get("_result", {}).get("status") == "ok"

    # ======= [10번] 댓글 삭제 =======
    @allure.id("TC-BD-10")
    @allure.story("댓글 삭제")
    def test_delete_comment(self, board_actions_api):
        article_id = "67214"
        comment_id = "38129"
        with allure.step(f"TC-BD-10: 댓글 {comment_id} 삭제"):
            response = board_actions_api.delete_comment(article_id, comment_id)
            assert response.status_code == 200
            
            data = response.json()
            assert data.get("_result", {}).get("status") == "ok"