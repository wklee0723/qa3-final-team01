import pytest
from apis.classlist_api import ClassList
from utils.config import CLASSROOM_ID

@pytest.fixture
def class_list_api(api_client):
    # 보내준 이미지의 ClassList 클래스를 가져와서 사용
    return ClassList(api_client)

def test_get_learning_status_structure(class_list_api):
    """
    [정상] 포스트맨 데이터 기반 학습 현황 구조 검증 테스트
    """
    print("\n\n=== [정상] 모든 학습 현황 데이터 조회 및 구조 검증 시작 ===")
    
    # 1. API 호출 (스크린샷의 /student/8868170/course 호출)
    response = class_list_api.classlist_get_all_imformation(CLASSROOM_ID)
    
    # 2. 기본 응답값 검증 (200 OK)
    print(f"▶ 응답 코드: {response.status_code}")
    assert response.status_code == 200
    
    data = response.json()
    # 응답이 리스트 형태인지 확인
    assert isinstance(data, list) 
    print(f"▶ 수신된 데이터 개수: {len(data)}건")
    print(data)

    # 3. 데이터 세부 구조 검증 (포스트맨 JSON 데이터 기준)
    if len(data) > 0:
        first_course = data[3]
        
        # 필수 필드 존재 여부 확인
        assert "course" in first_course
        assert "learning_progress" in first_course
        assert "test_score" in first_course
        
        # course 내부 상세 정보 확인
        course_info = first_course["course"]
        print(f"✅ 검증 대상 강의: {course_info.get('title')}")
        
        assert "id" in course_info
        assert "title" in course_info
        
        # 포스트맨 예시 데이터와 일치하는지 샘플 검증 (id: 759074)
        if course_info["id"] == 759074:
            print("▶ 샘플 데이터(ID: 759074) 정보 일치 확인")
            assert "[3기] 오리엔테이션" in course_info["title"]

@pytest.mark.parametrize("offset", [0, 5, 10, 15])
def test_get_learning_status_pagination(class_list_api, offset):
    """
    [정상] 페이징 테스트: offset {offset}, count 5 고정 조회
    """
    count = 5
    print(f"\n\n=== [정상] 학습 현황 페이징 테스트 시작 (offset: {offset}, count: {count}) ===")
    
    # 1. API 호출 (offset과 count를 파라미터로 넘겨줌)
    # ※ 만약 classlist_get_all_imformation 함수가 offset, count를 안 받는다면 api 파일부터 수정해야 해!
    response = class_list_api.classlist_get_each_page_imformation(
        classroom_id=CLASSROOM_ID, 
        offset=offset, 
        count=count
    )
    
    # 2. 응답 검증
    print(f"▶ 응답 코드: {response.status_code}")
    assert response.status_code == 200
    
    data = response.json()
    assert isinstance(data, list)
    
    # 3. 데이터 개수 확인 (count가 5니까 최대 5개까지만 와야 함)
    print(f"▶ 수신된 데이터 개수: {len(data)}건")
    assert len(data) <= count