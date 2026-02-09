from utils.api_client import ApiClient
from utils.config import BASE_CLASSROOM_URL, BASE_REST_URL, ORG_NAME

class SchedulesApi: 
    def __init__(self, api_client: ApiClient):
        self.client = api_client 
    
    def schedule_get_imformation(self,classroom_id):

        url = f"{BASE_CLASSROOM_URL}/schedule"
        params = {
        "classroom_id": classroom_id,
        "dt_start_ge": "2026-01-17T15:00:00.000Z",
        "dt_start_le":"2026-03-14T14:59:59.999Z",
        "count": 40 
    }
        return self.client.session.get(url, params=params)
    
    def schedule_into_lecureroom(self,lectureroom_id):
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/course/lectureroom/get/"
        params = {
            "lectureroom_id":lectureroom_id
        }
        return self.client.session.get(url, params=params)
    
    def schedule_get_custom_params(self, custom_params):
        url = f"{BASE_CLASSROOM_URL}/schedule"
        # 전달받은 custom_params를 그대로 쏴버림
        return self.client.session.get(url, params=custom_params)

       

