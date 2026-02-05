#파일명: board_actions_00.py
#작성자: 김나라
#작성일: 26/2/5
#대분류: 게시판 메뉴
#목적: 게시판 사용자 액션(게시글 CUD, 댓글 CRUD, 좋아요/ 좋아요 취소 , 정상/엣지) API 테스트 코드




from api_automation.utils.config import BASE_REST_URL, ORG_NAME
import time

class BoardActionsApi:
    def __init__(self, api_client):
        self.client = api_client  # conftest에서 제공하는 ApiClient 세션 사용

    def edit_article(self, payload):
        """게시글 등록 및 수정 (POST)"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/edit/"
        return self.client.session.post(url, data=payload)

    def create_test_article(self, classroom_id="a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"):
        """삭제 테스트 등을 위해 즉석에서 게시글을 생성하고 응답 객체를 반환"""
        payload = {
            "title": f"삭제테스트_{int(time.time())}",
            "content": "자동화 테스트용 게시글입니다.",
            "is_secret": "false",
            "classroom_id": classroom_id
        }
        return self.edit_article(payload)

    def add_article_like(self, article_id):
        """게시글 좋아요 추가"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/add/"
        return self.client.session.post(url, data={"board_article_id": article_id})

    def delete_article_like(self, article_id):
        """게시글 좋아요 취소"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/delete/"
        return self.client.session.post(url, data={"board_article_id": article_id})

    def edit_comment(self, payload):
        """댓글 작성 및 수정"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/edit/"
        return self.client.session.post(url, data=payload)

    def create_test_comment(self, article_id):
        """삭제 테스트 등을 위해 즉석에서 댓글을 생성하고 응답 객체를 반환"""
        payload = {"board_article_id": article_id, "content": "삭제용 테스트 댓글"}
        return self.edit_comment(payload)

    def add_comment_like(self, article_id, comment_id):
        """댓글 좋아요 추가"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/like/add/"
        payload = {"board_article_id": article_id, "article_comment_id": comment_id}
        return self.client.session.post(url, data=payload)

    def delete_comment_like(self, article_id, comment_id):
        """댓글 좋아요 취소"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/like/delete/"
        payload = {"board_article_id": article_id, "article_comment_id": comment_id}
        return self.client.session.post(url, data=payload)

    def delete_article(self, article_id):
        """게시글 삭제"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/delete/"
        return self.client.session.post(url, data={"board_article_id": article_id})

    def delete_comment(self, article_id, comment_id):
        """댓글 삭제"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/delete/"
        payload = {"board_article_id": article_id, "article_comment_id": comment_id}
        return self.client.session.post(url, data=payload)