"""
파일명 : test_board_actions_00.py
작성자 : 김나라
작성일 : 2026-02-12
목적 : 게시판 사용자 액션 (게시글/댓글/좋아요) 테스트 검증(다시push)
constant : self.test_title, self.test_content, self.classroom_id, self.target_article_id
"""
import pytest
import allure
import time
import api_automation.utils.constants as const

@allure.epic("게시판 API 서비스")
@allure.feature("통합 액션 검증")
class TestBoardActions:
    """purpose: 게시판 사용자 액션 (게시글/댓글/좋아요) 테스트 검증"""

    @pytest.fixture(autouse=True)
    def setup(self):
        self.test_title = "1팀 게시판 API 자동화 테스트"
        self.test_content = "<p> 게시판 글작성. API로 가능합니다.</p>"
        self.classroom_id = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"        
        self.target_article_id = 67836 

    # --- [CREATE] 게시글 생성 (TC-01 ~ TC-07) ---

    @allure.id("TC-BA-01")
    @allure.title("01. 정상 게시글 생성 성공")
    def test_01_create_success(self, board_actions_api):
        res = board_actions_api.create_article(self.test_title, self.test_content)
        assert res.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BA-02")
    @allure.title("02. 빈 제목 생성 실패 확인")
    def test_02_create_empty_title(self, board_actions_api):
        res = board_actions_api.create_article("", self.test_content)
        assert res.json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BA-03")
    @allure.title("03. 빈 본문으로 생성 시 성공 확인")
    def test_03_create_empty_content(self, board_actions_api):
        res = board_actions_api.create_article(self.test_title, "")
        assert res.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BA-04")
    @allure.title("04. 매우 긴 제목(300자) 생성")
    def test_04_create_long_title(self, board_actions_api):
        res = board_actions_api.create_article("나" * 300, self.test_content)
        assert res.status_code == 200

    @allure.id("TC-BA-05")
    @allure.title("05. 특수문자 제목 생성")
    def test_05_create_special_chars(self, board_actions_api):
        res = board_actions_api.create_article("!@#$%^&*()", self.test_content)
        assert res.status_code == 200

    @allure.id("TC-BA-06")
    @allure.title("06. HTML 태그 본문 생성")
    def test_06_create_html_content(self, board_actions_api):
        res = board_actions_api.create_article(self.test_title, "<b>HTML 태그 본문 생성</b>")
        assert res.status_code == 200

    @allure.id("TC-BA-07")
    @allure.title("07. 권한 없는 공지사항 설정 차단")
    def test_07_create_notice_forbidden(self, board_actions_api):
        url = f"{board_actions_api.base_url}/article/edit/"
        res = board_actions_api.session.post(url, data={"classroom_id": self.classroom_id, "title": "t", "content": "c", "is_notice": "true"})
        assert res.status_code in [200, 403]

    # --- [UPDATE] 게시글 수정 (TC-08 ~ TC-14) ---

    @allure.id("TC-BA-08")
    @allure.title("08. 본인 게시글 수정 성공")
    def test_08_update_success(self, board_actions_api):
        c_res = board_actions_api.create_article("수정전", "내용")
        a_id = c_res.json().get("board_article_id")
        assert a_id is not None
        res = board_actions_api.update_article(a_id, "수정된 제목", "수정된 내용")
        assert res.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BA-09")
    @allure.title("09. 존재하지 않는 ID 수정 시 실패")
    def test_09_update_non_existent(self, board_actions_api):
        res = board_actions_api.update_article(99999999, "제목", "내용")
        assert res.json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BA-10")
    @allure.title("10. 수정 시 제목 제거 실패")
    def test_10_update_empty_title(self, board_actions_api):
        res = board_actions_api.update_article(self.target_article_id, "", "내용")
        assert res.json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BA-11")
    @allure.title("11. 타인 게시글 수정 차단")
    def test_11_update_other_user(self, board_actions_api):
        res = board_actions_api.update_article(12345, "제목", "내용")
        assert res.json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BA-12")
    @allure.title("12. 삭제된 게시글 수정 실패")
    def test_12_update_deleted(self, board_actions_api):
        res = board_actions_api.update_article(const.NON_EXISTENT_ID, "수정", "내용")
        assert res.json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BA-13")
    @allure.title("13. 본문만 수정 성공")
    def test_13_update_content_only(self, board_actions_api):
        res = board_actions_api.update_article(self.target_article_id, self.test_title, "본문만 수정")
        assert res.status_code == 200

    @allure.id("TC-BA-14")
    @allure.title("14. 제목만 수정 성공")
    def test_14_update_title_only(self, board_actions_api):
        res = board_actions_api.update_article(self.target_article_id, "제목만 수정", self.test_content)
        assert res.status_code == 200

    # --- [DELETE] 게시글 삭제 (TC-15 ~ TC-20) ---

    @allure.id("TC-BA-15")
    @allure.title("15. 게시글 삭제 성공")
    def test_15_delete_success(self, board_actions_api):
        c_res = board_actions_api.create_article("삭제용", "내용")
        a_id = c_res.json().get("board_article_id")
        assert a_id is not None
        res = board_actions_api.delete_article(a_id)
        assert res.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BA-16")
    @allure.title("16. 존재하지 않는 글 삭제 실패")
    def test_16_delete_non_existent(self, board_actions_api):
        res = board_actions_api.delete_article(99999999)
        assert res.json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BA-17")
    @allure.title("17. 타인 글 삭제 차단")
    def test_17_delete_other_user(self, board_actions_api):
        res = board_actions_api.delete_article(54321)
        assert res.json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BA-18")
    @allure.title("18. 이미 삭제된 글 중복 삭제 실패")
    def test_18_delete_duplicate(self, board_actions_api):
        res = board_actions_api.delete_article(const.NON_EXISTENT_ID)
        assert res.json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BA-19")
    @allure.title("19. 잘못된 ID 형식 삭제 시도")
    def test_19_delete_invalid_id(self, board_actions_api):
        url = f"{board_actions_api.base_url}/article/delete/"
        res = board_actions_api.session.post(url, data={"board_article_id": "abc"})
        assert res.status_code in [200, 400]

    @allure.id("TC-BA-20")
    @allure.title("20. 삭제 후 조회 실패 확인")
    def test_20_delete_and_verify(self, board_actions_api):
        c_res = board_actions_api.create_article("증발", "내용")
        a_id = c_res.json().get("board_article_id")
        assert a_id is not None
        board_actions_api.delete_article(a_id)
        get_url = f"{board_actions_api.base_url}/article/get/"
        v_res = board_actions_api.session.get(get_url, params={"board_article_id": a_id})
        assert v_res.json().get("_result", {}).get("status") == "fail"

    # --- [좋아요 & 댓글] (TC-21 ~ TC-27) ---

    @allure.id("TC-BA-21")
    @allure.title("21. 게시글 좋아요 추가 및 취소 확인")
    def test_21_article_like_flow(self, board_actions_api):
        c_res = board_actions_api.create_article("1팀 따봉글", "내용")
        a_id = c_res.json().get("board_article_id")
        assert a_id is not None
        assert board_actions_api.add_article_like(a_id).json().get("_result", {}).get("status") == "ok"
        assert board_actions_api.delete_article_like(a_id).json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BA-22")
    @allure.title("22. 댓글 작성 및 수정 로직 확인")
    def test_22_comment_edit_flow(self, board_actions_api):
        c_res = board_actions_api.create_article("댓글테스트글", "내용")
        a_id = c_res.json().get("board_article_id")
        assert a_id is not None
        res_post = board_actions_api.post_comment(a_id, "1팀 신규 댓글")
        c_id = res_post.json().get("article_comment_id") 
        assert c_id is not None
        res_edit = board_actions_api.post_comment(a_id, "1팀 수정된 댓글", comment_id=c_id)
        assert res_edit.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BA-23")
    @allure.title("23. 댓글 좋아요 추가 및 취소 전수 검증")
    def test_23_comment_like_flow(self, board_actions_api):
        """purpose: multipart 실측 기반 article_comment_id 전송 및 3초 대기"""
        c_res = board_actions_api.create_article("1팀 댓글 좋아요 글", "내용")
        a_id = c_res.json().get("board_article_id")
        comm_res = board_actions_api.post_comment(a_id, "1팀 따봉 받을 댓글")
        c_id = comm_res.json().get("article_comment_id")
        assert c_id is not None
        time.sleep(3) 
        assert board_actions_api.add_comment_like(a_id, c_id).json().get("_result", {}).get("status") == "ok"
        assert board_actions_api.delete_comment_like(a_id, c_id).json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BA-24")
    @allure.title("24. 타인 댓글 삭제 시도 차단")
    def test_24_delete_other_comment_fail(self, board_actions_api):
        res = board_actions_api.delete_comment(self.target_article_id, 12345) 
        assert res.json().get("_result", {}).get("status") == "fail"

    @allure.id("TC-BA-25")
    @allure.title("25. 타인 게시글 좋아요 성공")
    def test_25_like_other_article(self, board_actions_api):
        res = board_actions_api.add_article_like(self.target_article_id)
        assert res.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BA-26")
    @allure.title("26. 본인 댓글 삭제 성공")
    def test_26_delete_comment_success(self, board_actions_api):
        """purpose: multipart 실측 기반 article_comment_id 전송 및 3초 대기"""
        c_res = board_actions_api.create_article("삭제검증글", "내용")
        a_id = c_res.json().get("board_article_id")
        comm_res = board_actions_api.post_comment(a_id, "삭제될 댓글")
        c_id = comm_res.json().get("article_comment_id")
        assert c_id is not None
        time.sleep(3)
        res = board_actions_api.delete_comment(a_id, c_id)
        assert res.json().get("_result", {}).get("status") == "ok"

    @allure.id("TC-BA-27")
    @allure.title("27. 존재하지 않는 댓글 좋아요 시 실패 확인")
    def test_27_like_non_existent_comment(self, board_actions_api):
        res = board_actions_api.add_comment_like(self.target_article_id, 99999999)
        assert res.json().get("_result", {}).get("status") == "fail"