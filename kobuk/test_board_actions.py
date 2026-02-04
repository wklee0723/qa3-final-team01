import pytest
import requests
import allure
from api_automation.utils.config import BASE_REST_URL, ORG_NAME, COMMON_HEADERS

##TC-BD-01 : 게시글 등록 , TC-BO-02 : 게시글 수정
##TC-BD-03 : 게시글 좋아요 추가 , TC-BD-04 : 게시글 좋아요 취소
##TC-BD-05 : 댓글 작성 , TC-BD-06 : 댓글 수정, TC-BD-07 : 댓글 좋아요 추가 , TC-BD-08 : 댓글 좋아요 취소
##TC-BD-09 : 게시글 삭제 , TC-BD-10 : 댓글 삭제


@allure.feature("게시판 API - 사용자 액션 통합")
class TestBoardActions:

    @allure.id("TC-BD-01")
    @allure.story("게시글 등록")
    def test_create_article(self):
        """TC-BD-01: 새로운 게시글 등록"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/edit/"
        payload = {
            "title": "kobuk 자동화 신규 등록",
            "content": "API 자동화 테스트를 통한 게시글 생성",
            "is_secret": "false",
            "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
        }
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-02")
    @allure.story("게시글 수정")
    def test_update_article(self):
        """TC-BD-02: 기존 게시글 수정"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/edit/"
        payload = {
            "board_article_id": "67210", # 요청하신 ID 반영
            "title": "kobuk 포스트맨 등록 77", # 요청하신 제목 반영
            "content": "<p>내용이 성공적으로 수정되었습니다.</p>",
            "is_secret": "false",
            "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
        }
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-03")
    @allure.story("게시글 좋아요 추가")
    def test_add_article_like(self):
        """TC-BD-03: 게시글 좋아요 추가"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/add/"
        payload = {"board_article_id": "67209"} # 요청하신 ID 반영
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200

    @allure.id("TC-BD-04")
    @allure.story("게시글 좋아요 취소")
    def test_delete_article_like(self):
        """TC-BD-04: 게시글 좋아요 취소"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/delete/"
        payload = {"board_article_id": "67208"} # 요청하신 ID 반영
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200

    @allure.id("TC-BD-05")
    @allure.story("댓글 작성")
    def test_add_comment(self):
        """TC-BD-05: 댓글 작성"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/edit/"
        payload = {
            "board_article_id": "67210", # 요청하신 ID 반영
            "content": "TC-BD-05 자동화 댓글 작성"
        }
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200
        assert "article_comment_id" in response.json()

    @allure.id("TC-BD-06")
    @allure.story("댓글 수정")
    def test_edit_comment(self):
        """TC-BD-06: 댓글 수정"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/edit/"
        payload = {
            "board_article_id": "67210",
            "article_comment_id": "38108", # 요청하신 ID 반영
            "content": "TC-BD-06 댓글 내용 수정 완료"
        }
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-07")
    @allure.story("댓글 좋아요 추가")
    def test_add_comment_like(self):
        """TC-BD-07: 댓글 좋아요 추가"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/like/add/"
        payload = {
            "board_article_id": "67210",
            "article_comment_id": "38109" # 요청하신 ID 반영
        }
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200

    @allure.id("TC-BD-08")
    @allure.story("댓글 좋아요 취소")
    def test_delete_comment_like(self):
        """TC-BD-08: 댓글 좋아요 취소"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/like/delete/"
        payload = {
            "board_article_id": "67210",
            "article_comment_id": "38110" # 요청하신 ID 반영
        }
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200

    @allure.id("TC-BD-09")
    @allure.story("게시글 삭제")
    def test_delete_article(self):
        """TC-BD-09: 게시글 삭제"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/delete/"
        payload = {"board_article_id": "67207"} # 요청하신 ID 반영
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-10")
    @allure.story("댓글 삭제")
    def test_delete_comment(self):
        """TC-BD-10: 댓글 삭제"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/delete/"
        payload = {
            "board_article_id": "67210",
            "article_comment_id": "38111" # 요청하신 ID 반영
        }
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200
        assert response.json().get("_result", {}).get("status") == "ok"