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
    

    