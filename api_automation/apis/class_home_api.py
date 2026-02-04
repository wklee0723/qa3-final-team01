# """
# 파일명: chat_main_page.py
# 작성자: 박예진
# 작성일: 모름 (최종 수정일 : 12/21)
# 목적: 헬피챗 채팅 페이지의 UI 요소와 동작을 캡슐화한 Page Object

# 설명:
# - ChatMainPage : 텍스트 입력, 보내기, 답변여부/접근, 답변 복사, 답변 다시생성
# - ChatReplyScroll : 긴 답변 스크롤, '맨 아래로 스크롤' 버튼
# - AIMakeImage : 이미지 생성, 이미지 '확대'버튼, 이미지 '다운로드' 버튼

# """

from utils.api_client import ApiClient
from utils.config import BASE_DASHBOARD_URL


class ClassHomeAPI:
    def __init__(self, api_client: ApiClient):
        self.client = api_client  


    # 이름, 학습 진행률 가져오는 API
    # {{dashboard_url}}/student/8867150?classroom_id=a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc
    def get_name_and_learning_progress(self, student_id, classroom_id):
    
        url = f"{BASE_DASHBOARD_URL}/student/{student_id}"
        params = {
            "classroom_id": classroom_id
        }
        return self.client.session.get(url, params=params)
    

    