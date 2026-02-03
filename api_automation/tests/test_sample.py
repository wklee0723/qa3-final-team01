import requests

# =====================
# 설정값
# =====================
BASE_URL = "https://api-classroom.elice.io"
CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
AUTH_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJfaWQiOjg4NjQzNjksIm5vbmNlIjoiUWxxaEZVUGRKbzVZazVwZyIsImlhdCI6MTc2NjUzNzA2NCwiaXNzIjoiZWxpY2UtYWNjb3VudC1hcGkifQ.3kahS9g8adTjXxO4gXxxa0Jcrd9ZkjYioW6rqVOMX7Y"

# =====================
# 요청 구성
# =====================
endpoint = f"/classroom/{CLASSROOM_ID}/course"
url = f"{BASE_URL}{endpoint}"

params = {
    "skip": 0,
    "count": 10
}

headers = {
    "accept": "*/*",
    "authorization": f"Bearer {AUTH_TOKEN}",
    "origin": "https://qatrack.elice.io",
    "referer": "https://qatrack.elice.io/",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36",
    "x-elice-org-name-short": "qatrack",
}

# =====================
# 요청 실행
# =====================
response = requests.get(url, headers=headers, params=params)

print("Status Code:", response.status_code)

try:
    print("Response JSON:")    
    print(response.json())
except ValueError:
    print("Response Text:")
    print(response.text)
