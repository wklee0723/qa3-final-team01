import requests

def get_schedule(token, classroom_id):
    url = "https://api-classroom.elice.io/schedule"
    
    # 쿼리 파라미터 설정
    params = {
        "classroom_id": classroom_id,
        "dt_start_ge": "2026-01-17T15:00:00.000Z",
        "dt_start_le":"2026-03-14T14:59:59.999Z",
        "count": "40"    # Postman에 있던 값
    }
    
    # 헤더 설정 (Postman 캡처 화면 참고)
    headers = {
        "Authorization": f"Bearer {token}",
        "x-elice-org-name-short": "qatrack",
        "Accept": "*/*",
        "User-Agent": "PostmanRuntime/7.51.0"
    }
    
    response = requests.get(url, params=params, headers=headers)
    return response