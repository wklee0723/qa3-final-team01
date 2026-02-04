import pytest
from utils.api_client import ApiClient
from apis.schedule_api import SchedulesApi

CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"

@pytest.fixture
def schedule_api(api_client):
    return SchedulesApi(api_client)
#어어어
