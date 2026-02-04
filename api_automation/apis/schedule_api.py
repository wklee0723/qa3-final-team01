from utils.api_client import ApiClient
from utils.config import BASE_CLASSROOM_URL, BASE_REST_URL, ORG_NAME

class SchedulesApi: 
    LECTURE_ROOM_ID = 135107
    def __init__(self, api_client: ApiClient):
        self.client = api_client 
    
    def schedule_get_imformation(self,classroom_id,count=20):

        url = f"{BASE_REST_URL}/schedule"
        params = {
        "classroom_id": classroom_id,
        "dt_start_ge": "2026-01-17T15:00:00.000Z",
        "dt_start_le":"2026-03-14T14:59:59.999Z"    
    }
        return self.client.session.get(url, params=params)
       

