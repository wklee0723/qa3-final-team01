import pytest
import requests
import allure
import sys
import os

# 모듈 경로 문제 해결을 위해 현재 경로 추가
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from api_automation.utils.config import BASE_REST_URL, ORG_NAME, COMMON_HEADERS
except ImportError:
    # 경로 로드 실패 시 가이드 출력
    print("\n[ERROR] api_automation 모듈을 찾을 수 없습니다. 실행 위치를 확인하세요.")

@allure.feature("게시판 API - 사용자 액션 통합")
class TestBoardActions:

    @allure.id("TC-BD-01")
    @allure.story("게시글 등록")
    def test_create_article(self):
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/edit/"
        payload = {
            "title": "TC-BD-01 신규 등록",
            "content": "자동화 테스트 게시글",
            "is_secret": "false",
            "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
        }
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-02")
    @allure.story("게시글 수정")
    def test_update_article(self):
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/edit/"
        payload = {
            "board_article_id": "67211",
            "title": "kobuk 포스트맨 등록 99",
            "content": "api 테스트로 수정된 내용입니다.",
            "is_secret": "false",
            "classroom_id": "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
        }
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200
        assert response.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BD-03")
    @allure.story("게시글 좋아요 추가")
    def test_add_article_like(self):
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/add/"
        response = requests.post(url, headers=COMMON_HEADERS, data={"board_article_id": "67208"})
        assert response.status_code == 200

    @allure.id("TC-BD-04")
    @allure.story("게시글 좋아요 취소")
    def test_delete_article_like(self):
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/delete/"
        response = requests.post(url, headers=COMMON_HEADERS, data={"board_article_id": "67209"})
        assert response.status_code == 200

    @allure.id("TC-BD-05")
    @allure.story("댓글 작성")
    def test_add_comment(self):
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/edit/"
        payload = {"board_article_id": "67209", "content": "TC-BD-05 댓글"}
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200

    @allure.id("TC-BD-06")
    @allure.story("댓글 수정")
    def test_edit_comment(self):
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/edit/"
        payload = {
            "board_article_id": "67209",
            "article_comment_id": "38115",
            "content": "TC-BD-06 수정 내용"
        }
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200

    @allure.id("TC-BD-07")
    @allure.story("댓글 좋아요 추가")
    def test_add_comment_like(self):
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/like/add/"
        payload = {"board_article_id": "67209", "article_comment_id": "38116"}
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200

    @allure.id("TC-BD-08")
    @allure.story("댓글 좋아요 취소")
    def test_delete_comment_like(self):
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/like/delete/"
        payload = {"board_article_id": "67209", "article_comment_id": "38117"}
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200

    @allure.id("TC-BD-09")
    @allure.story("게시글 삭제")
    def test_delete_article(self):
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/delete/"
        response = requests.post(url, headers=COMMON_HEADERS, data={"board_article_id": "67206"})
        assert response.status_code == 200

    @allure.id("TC-BD-10")
    @allure.story("댓글 삭제")
    def test_delete_comment(self):
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/delete/"
        payload = {"board_article_id": "67209", "article_comment_id": "38118"}
        response = requests.post(url, headers=COMMON_HEADERS, data=payload)
        assert response.status_code == 200