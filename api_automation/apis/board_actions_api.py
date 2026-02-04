from api_automation.utils.config import BASE_REST_URL, ORG_NAME

class BoardActionsApi:
    def __init__(self, api_client):
        self.client = api_client  # conftest에서 제공하는 ApiClient 세션 사용

    def edit_article(self, payload):
        """TC-BD-01/02: 게시글 등록 및 수정 (POST)"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/edit/"
        return self.client.session.post(url, data=payload)

    def add_article_like(self, article_id):
        """TC-BD-03: 게시글 좋아요 추가"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/add/"
        return self.client.session.post(url, data={"board_article_id": article_id})

    def delete_article_like(self, article_id):
        """TC-BD-04: 게시글 좋아요 취소"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/delete/"
        return self.client.session.post(url, data={"board_article_id": article_id})

    def edit_comment(self, payload):
        """TC-BD-05/06: 댓글 작성 및 수정"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/edit/"
        return self.client.session.post(url, data=payload)

    def add_comment_like(self, article_id, comment_id):
        """TC-BD-07: 댓글 좋아요 추가"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/like/add/"
        payload = {"board_article_id": article_id, "article_comment_id": comment_id}
        return self.client.session.post(url, data=payload)

    def delete_comment_like(self, article_id, comment_id):
        """TC-BD-08: 댓글 좋아요 취소"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/like/delete/"
        payload = {"board_article_id": article_id, "article_comment_id": comment_id}
        return self.client.session.post(url, data=payload)

    def delete_article(self, article_id):
        """TC-BD-09: 게시글 삭제"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/delete/"
        return self.client.session.post(url, data={"board_article_id": article_id})

    def delete_comment(self, article_id, comment_id):
        """TC-BD-10: 댓글 삭제"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/delete/"
        payload = {"board_article_id": article_id, "article_comment_id": comment_id}
        return self.client.session.post(url, data=payload)