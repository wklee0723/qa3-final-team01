import pytest
from apis.class_home_api import ClassHomeAPI

STUDENT_ID = 8867150
CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"

@pytest.fixture
def student_api(api_client):
    return ClassHomeAPI(api_client)

# ======= 사용자 이름 & 학습 진행률 받아오는 정상 케이스 =========
def test_get_name_and_learning_progress(student_api):
    response = student_api.get_name_and_learning_progress(
        student_id = STUDENT_ID,
        classroom_id = CLASSROOM_ID
    )

    assert response.status_code == 200

    data = response.json()

    # 필수필드 확인
    assert "account" in data
    assert "learning_progress" in data
    assert "fullname" in data["account"]
    
    # 타입 검증
    assert isinstance(data["account"], dict)
    assert isinstance(data["account"]["fullname"], str)
    assert isinstance(data["learning_progress"], (str, int, float))

    # 값 검증
    assert data["account"]["fullname"].strip() != ""
    progress = float(data["learning_progress"])
    assert 0 <= progress <= 100


  




