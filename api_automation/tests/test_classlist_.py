"""
파일명: test_classlist.py
작성자: 김성호
작성일: 26/2/9
대분류: 클래스 홈 페이지
목적: 
- 학습현황 모든 목록 가져오기
- 학습현황 1~4페이지에 보이는 각 5개 요소 가져오기
"""
import pytest
from apis.classlist_api import ClassList
from utils.config import CLASSROOM_ID

@pytest.fixture
def class_list_api(api_client):
    # 보내준 이미지의 ClassList 클래스를 가져와서 사용
    return ClassList(api_client)
#학습현황 모든 목록 가져오기
def test_get_learning_status_structure(class_list_api):
    """
    [정상] 포스트맨 데이터 기반 학습 현황 구조 검증 테스트
    """
    print("\n\n=== [정상] 모든 학습 현황 데이터 조회 및 구조 검증 시작 ===")
    
    # 1. API 호출 
    response = class_list_api.classlist_get_all_imformation(CLASSROOM_ID)
    
    # 2. 기본 응답값 검증 (200 OK)
    print(f"▶ 응답 코드: {response.status_code}")
    assert response.status_code == 200
    
    data = response.json()
    # 응답이 리스트 형태인지 확인
    assert isinstance(data, list) 
    print(f"▶ 수신된 데이터 개수: {len(data)}건")
    titles = [item['course']['title'] for item in data]
    print(f"▶\n{titles}")

    # 3. 데이터 세부 구조 검증 (포스트맨 JSON 데이터 기준)
    if len(data) > 0:
        first_course = data[0]
        
        # 필수 필드 존재 여부 확인
        assert "course" in first_course
        assert "learning_progress" in first_course
        assert "test_score" in first_course
        
        # course 내부 상세 정보 확인
        course_info = first_course["course"]
        print(f"✅ 검증 대상 강의: {course_info.get('title')}")
        
        assert "id" in course_info
        assert "title" in course_info
        
        #데이터와 일치하는지 샘플 검증 (id: 759074)
        if course_info["id"] == 759074:
            print("▶ 샘플 데이터(ID: 759074) 정보 일치 확인")
            assert "[3기] 오리엔테이션" in course_info["title"]


# 각 페이지 학습현황 목록 반환 테스트
# ids를 사용해서 offset 값을 'n페이지'라는 문구로 치환해줌
@pytest.mark.parametrize("offset, page_name", [
    (0, "1페이지"), 
    (5, "2페이지"), 
    (10, "3페이지"), 
    (15, "4페이지")
], ids=["1페이지", "2페이지", "3페이지", "4페이지"])
def test_get_learning_status_pagination(class_list_api, offset, page_name):
    """
    [정상] 페이징 검증: {page_name} (offset {offset}) 조회 및 제목 출력
    """
    count = 5
    print(f"\n\n=== [정상] {page_name} 데이터 검증 시작 (offset: {offset}) ===")
    
    # API 호출
    response = class_list_api.classlist_get_each_page_imformation(
        classroom_id=CLASSROOM_ID, 
        offset=offset, 
        count=count
    )
    
    assert response.status_code == 200
    data = response.json()
    
    # 제목들만 쏙쏙 뽑아서 리스트로 만들기
    if len(data) > 0:
        titles = [item['course']['title'] for item in data]
        print(f"▶ {page_name} 강의 목록 ({len(data)}건):")
        for i, title in enumerate(titles, 1):
            print(f"   {i}. {title}") # 1. 제목, 2. 제목... 형태로 출력
            
        # 데이터 개수 검증
        assert len(data) <= count
    else:
        print(f"⚠️ {page_name}에 데이터가 없습니다.")