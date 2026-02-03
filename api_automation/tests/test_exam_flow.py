'''
입장 → 응시 → 제출 → 재응시

Step	역할	Method	Endpoint (Target)	비고
1	권한 확인			강의실 접근 권한 체크
2	과목 정보			과목 메타데이터 로딩
3	시험 입장			테스트 시작
4	응시 (Wait)	N/A	Flow Control Action (Pause)	Think Time (3s~5s)
문제 푸는 시간 시뮬레이션
5	시험 제출			답안 제출 및 종료
6	재응시			테스트 재응시

ticket, test, reset

1. 샌드박스 클릭
#200
GET https://api-rest.elice.io/org/qatrack/course/get/?course_id=768575
GET https://api-classroom.elice.io/classroom/a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc/course/768575
GET https://api-course.elice.io/helpy/enabled?classroom_id=a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc&elice_course_id=768575
GET https://api-course.elice.io/course/768575?elice_course_id=768575
GET https://api-rest.elice.io/org/qatrack/course/certificate/get/?course_id=768575
GET https://api-rest.elice.io/org/qatrack/dashboard/user/lecture_page/list/?course_id=768575&user_id=18131003
GET https://api-course.elice.io/lecture/6658973?elice_course_id=768575
GET https://api-course.elice.io/lecture/6658973/stats?elice_course_id=768575
GET https://api-course.elice.io/lecture?filter_parent_lecture_id=null&skip=0&count=1&elice_course_id=768575
GET https://api-course.elice.io/course/768575/stats?elice_course_id=768575
GET https://api-rest.elice.io/org/qatrack/course/get/?course_id=768575
GET https://api-course.elice.io/lecture_page?filter_lecture_id=6658973&filter_locator_type=0&skip=0&count=1&elice_course_id=768575
GET https://api-course.elice.io/lecture/6658973/path?elice_course_id=768575
GET https://api-course.elice.io/lecture/6658973/prev?filter_is_opened=true&elice_course_id=768575
GET https://api-course.elice.io/lecture/6658973/next?filter_is_opened=true&elice_course_id=768575
GET https://api-course.elice.io/lecture/6658973/path?elice_course_id=768575
GET https://api-course.elice.io/lecture_page?filter_lecture_id=6658973&filter_locator_type=0&filter_is_opened=true&skip=0&count=10&elice_course_id=768575
GET https://api-course.elice.io/lecture_page/count?filter_lecture_id=6658973&filter_locator_type=0&filter_is_opened=true&elice_course_id=768575
GET https://api-course.elice.io/course/768575/curriculum?elice_course_id=768575
GET https://api-course.elice.io/lecture_page/stats?filter_lecture_id=6658973&filter_locator_type=0&filter_is_opened=true&skip=0&count=10&elice_course_id=768575
GET https://api-course.elice.io/lecture/count?filter_parent_lecture_id=6658973&filter_contain_recommend=false&elice_course_id=768575
GET https://api-course.elice.io/lecture/6658973?elice_course_id=768575
GET https://api-dashboard.elice.io/student/8864369/lecture?classroom_id=a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc&course_id=768575&filter_lecture_id=6658973&offset=0&count=1&elice_course_id=768575
GET https://api-course.elice.io/lecture?filter_parent_lecture_id=6658973&filter_contain_recommend=false&skip=0&count=40&elice_course_id=768575
GET https://api-course.elice.io/lecture_page/count?filter_lecture_id=6658973&filter_locator_type=0&elice_course_id=768575
GET https://api-course.elice.io/lecture/count?filter_parent_lecture_id=null&filter_contain_recommend=false&elice_course_id=768575
GET https://api-course.elice.io/lecture?filter_parent_lecture_id=null&filter_contain_recommend=false&skip=0&count=40&elice_course_id=768575
GET https://api-course.elice.io/lecture_page/count?filter_locator_type=0&elice_course_id=768575
GET https://api-dashboard.elice.io/student/8864369/lecture?classroom_id=a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc&course_id=768575&filter_lecture_id=6658973&offset=0&count=1&elice_course_id=768575

#403
GET https://api-classroom.elice.io/classroom/a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc/classroom_ticket/info





6. 재응시 클릭
#200
GET https://api-channel.elice.io/channel/stat
POST https://api-rest.elice.io/org/qatrack/lecture/test/reset/by_self/ *
GET https://api-course.elice.io/course/768575/stats?elice_course_id=768575
GET https://api-course.elice.io/lecture/6658973?elice_course_id=768575
GET https://api-course.elice.io/lecture/6658973/stats?elice_course_id=768575
GET https://api-rest.elice.io/org/qatrack/course/lectureroom/list/?offset=0&count=1&filter_conditions=%7B%22lecture_id%22%3A6658973%2C%22purpose%22%3A0%2C%22is_closed%22%3Afalse%2C%22is_section_schedule_exist%22%3Afalse%7D


3. 시험입장(테스트시작 클릭)
#200
POST https://api-account.elice.io/login/otp *
GET https://api-rest.elice.io/global/organization/get/?organization_name_short=qatrack
GET https://api-rest.elice.io/global/account/get/
GET https://api-rest.elice.io/org/qatrack/course/get/?course_id=768575
GET https://api-rest.elice.io/org/qatrack/user/get/
GET https://api-account.elice.io/account/me
GET https://api-rest.elice.io/org/qatrack/lecture/get/?lecture_id=6658973
GET https://api-rest.elice.io/org/qatrack/course/lectureroom/list/?offset=0&count=1&filter_conditions=%7B%22lecture_id%22%3A6658973%2C%22purpose%22%3A0%2C%22is_closed%22%3Afalse%7D
GET https://api-rest.elice.io/org/qatrack/user/lecture/test/enter/ * {lecture_id:6658973}
POST https://api-rest.elice.io/org/qatrack/user/lecture/test/start/
GET https://api-rest.elice.io/org/qatrack/lecture/get/?lecture_id=6658973
GET https://api-rest.elice.io/org/qatrack/course/lectureroom/list/?offset=0&count=1&filter_conditions=%7B%22lecture_id%22%3A6658973%2C%22purpose%22%3A0%2C%22is_closed%22%3Afalse%7D
POST https://api-rest.elice.io/global/account/event/join/
GET https://api-rest.elice.io/org/qatrack/lecture/get/?lecture_id=6658973
GET https://api-rest.elice.io/org/qatrack/course/lectureroom/list/?offset=0&count=1&filter_conditions=%7B%22lecture_id%22%3A6658973%2C%22purpose%22%3A0%2C%22is_closed%22%3Afalse%7D
GET https://api-rest.elice.io/org/qatrack/cheat/user/get/?user_id=18131003&lecture_id=6658973
GET https://api-rest.elice.io/org/qatrack/lecture_page/resolve/?lecture_page_id=54716206
POST https://api-rest.elice.io/org/qatrack/material_quiz/options_set/select/ *
GET https://api-rest.elice.io/org/qatrack/lecture_page/resolve/?lecture_page_id=54716206
GET https://api-rest.elice.io/org/qatrack/cheat/user/get/?user_id=18131003&lecture_id=6658973
GET https://api-rest.elice.io/org/qatrack/material_quiz/get/?material_quiz_id=54716206
GET https://api-rest.elice.io/org/qatrack/lecture_page/resolve/?material_id=54716206&material_type=5
GET https://api-rest.elice.io/org/qatrack/lecture_page/get/?lecture_page_id=54716206
GET https://api-rest.elice.io/org/qatrack/course/get/?course_id=768575
GET https://api-rest.elice.io/org/qatrack/lecture/get/?lecture_id=6658973
GET https://api-course.elice.io/course/768575?elice_course_id=768575
GET https://api-rest.elice.io/global/organization/get/?organization_name_short=qatrack
GET https://api-rest.elice.io/org/qatrack/material_quiz/response/get/?quiz_response_id=33904835
GET https://api.channel.io/front/v8/channels/21195/events
PATCH https://api.channel.io/front/v8/users/me


4. 제출
#200
POST https://api-rest.elice.io/org/qatrack/material_quiz/response/add/
GET https://api-rest.elice.io/org/qatrack/material_quiz/response/get/?quiz_response_id=33905180
POST https://api-rest.elice.io/org/qatrack/material_quiz/options_set/select/
GET https://api-rest.elice.io/org/qatrack/lecture/get/?lecture_id=6658973
GET https://api-rest.elice.io/org/qatrack/material_quiz/get/?material_quiz_id=54716206
GET https://api-rest.elice.io/org/qatrack/course/lectureroom/list/?offset=0&count=1&filter_conditions=%7B%22lecture_id%22%3A6658973%2C%22purpose%22%3A0%2C%22is_closed%22%3Afalse%7D
GET https://api-rest.elice.io/org/qatrack/lecture_page/resolve/?material_id=54716206&material_type=5
GET https://api-rest.elice.io/org/qatrack/cheat/user/get/?user_id=18131003&lecture_id=6658973
GET https://api-rest.elice.io/org/qatrack/lecture_page/resolve/?lecture_page_id=54716206
GET https://api-rest.elice.io/org/qatrack/lecture_page/get/?lecture_page_id=54716206
GET https://api-rest.elice.io/org/qatrack/material_quiz/get/?material_quiz_id=54716206
GET https://api-rest.elice.io/org/qatrack/material_quiz/response/get/?quiz_response_id=33905180
GET https://api-rest.elice.io/org/qatrack/course/get/?course_id=768575
GET https://api-rest.elice.io/org/qatrack/lecture/get/?lecture_id=6658973
GET https://api-course.elice.io/course/768575?elice_course_id=768575


# X
GET https://api-rest.elice.io/org/qatrack/lecture_page/resolve/?lecture_page_id=54716206



5-1. 테스트 종료
#200
POST https://api-rest.elice.io/org/qatrack/user/lecture/test/stop/

5-2. 다음
#200
GET https://api-rest.elice.io/global/organization/get/?organization_domain=qatrack.elice.io
GET https://api-account.elice.io/account/me
GET https://api-rest.elice.io/global/account/get/
GET https://api-rest.elice.io/org/qatrack/user/get/?_ts=1770028545369
GET https://api-rest.elice.io/global/organization/unread_message_count/get/?organization_id=4653
POST https://api-rest.elice.io/global/account/event/join/
GET https://api-rest.elice.io/global/organization/mlapi/list/?offset=0&count=40&organization_id=4653
POST https://api-rest.elice.io/global/auth/otp_key/make/
GET https://api-rest.elice.io/org/qatrack/course/get/?course_id=768575
GET https://api-rest.elice.io/global/account/cert/list/?account_id=8864369&offset=0&count=1
GET https://api-rest.elice.io/global/organization/get/?organization_domain=qatrack.elice.io
GET https://api-rest.elice.io/global/organization/mlapi/list/?offset=0&count=40&organization_id=4653
GET https://api-rest.elice.io/global/organization/get/?organization_domain=qatrack.elice.io
POST https://api-rest.elice.io/global/account/event/join/
GET https://api-rest.elice.io/org/qatrack/course/get/?course_id=768575
GET https://api-rest.elice.io/org/qatrack/chat/room/list/?last_datetime=1770028547356&count=1
GET https://api-rest.elice.io/global/account/cert/list/?account_id=8864369&offset=0&count=1
GET https://api-rest.elice.io/org/qatrack/chat/room/list/?last_datetime=1770028547357&count=1
GET https://api-rest.elice.io/global/organization/get/?organization_domain=qatrack.elice.io
GET https://api-classroom.elice.io/classroom/a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc
GET https://api-classroom.elice.io/classroom/a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc/course/768575
POST https://api-rest.elice.io/global/account/event/join/
GET https://api-notification.elice.io/notification_stat
GET https://api-classroom.elice.io/classroom/a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc
GET https://api-org.elice.io/session/count?filter_status=activated&filter_session_type=course_section
POST https://api-rest.elice.io/org/qatrack/activity/recent_view/add/
GET https://api-rest.elice.io/global/organization/get/?organization_domain=qatrack.elice.io
POST https://api-account.elice.io/login/otp
POST https://api.channel.io/front/v8/channels/21195/events
GET https://api-rest.elice.io/global/account/get/
GET https://api-rest.elice.io/org/qatrack/user/get/
GET https://api-rest.elice.io/global/organization/mlapi/list/?organization_id=4653&offset=0&count=40
GET https://api-classroom.elice.io/v2/classroom/a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc/course/progress?skip=0&count=40
POST https://api-rest.elice.io/global/account/event/join/
POST https://api.channel.io/front/v8/channels/21195/events
PATCH https://api.channel.io/front/v8/users/me
GET https://api-rest.elice.io/org/qatrack/dashboard/user/lecture_page/list/?course_id=768575&user_id=18131003
GET https://api-rest.elice.io/org/qatrack/course/certificate/get/?course_id=768575
GET https://api-course.elice.io/course/768575/stats?elice_course_id=768575
GET https://api-course.elice.io/lecture/6658973/path?elice_course_id=768575
GET https://api-course.elice.io/lecture/6658973?elice_course_id=768575
GET https://api-course.elice.io/lecture/6658973/stats?elice_course_id=768575
GET https://api-course.elice.io/course/768575/next_lecture_page?elice_course_id=768575
GET https://api-rest.elice.io/global/help_center_post/list/?comment_count=1&count=40&sort_by=last_commented_datetime.desc&filter_conditions=%7B%22%24and%22%3A%5B%7B%22student_user_id%22%3A18131003%7D%2C%7B%22organization_mlapi_id%22%3A22693%7D%5D%7D&offset=0
GET https://api-rest.elice.io/global/aibot/question/list/?offset=0&count=40&filter_scope=help_center
GET https://api-course.elice.io/helpy/enabled
PATCH https://api.channel.io/front/v8/users/me
GET https://api-course.elice.io/lecture/count?filter_parent_lecture_id=6658973&filter_contain_recommend=false&elice_course_id=768575
GET https://api-course.elice.io/lecture?filter_parent_lecture_id=null&skip=0&count=1&elice_course_id=768575
GET https://api-rest.elice.io/org/qatrack/course/get/?course_id=768575
GET https://api-course.elice.io/helpy/enabled?classroom_id=a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc&elice_course_id=768575
GET https://api-course.elice.io/course/768575?elice_course_id=768575
GET https://api-classroom.elice.io/classroom/a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc/course?skip=0&count=1
GET https://api-course.elice.io/lecture/6658973?elice_course_id=768575
GET https://api-course.elice.io/lecture_page?filter_lecture_id=6658973&filter_locator_type=0&skip=0&count=1&elice_course_id=768575
GET https://api-rest.elice.io/org/qatrack/course/get/?course_id=768575
GET https://api-course.elice.io/lecture?filter_parent_lecture_id=6658973&filter_contain_recommend=false&skip=0&count=40&elice_course_id=768575
GET https://api-course.elice.io/lecture/6658973/path?elice_course_id=768575
GET https://api-course.elice.io/lecture/6658973/prev?filter_is_opened=true&elice_course_id=768575
GET https://api-course.elice.io/lecture/6658973/next?filter_is_opened=true&elice_course_id=768575
GET https://api-course.elice.io/lecture_page?filter_lecture_id=6658973&filter_locator_type=0&filter_is_opened=true&skip=0&count=10&elice_course_id=768575
GET https://api-course.elice.io/lecture_page/count?filter_lecture_id=6658973&filter_locator_type=0&filter_is_opened=true&elice_course_id=768575
GET https://api-course.elice.io/lecture_page/stats?filter_lecture_id=6658973&filter_locator_type=0&filter_is_opened=true&skip=0&count=10&elice_course_id=768575
GET https://api-course.elice.io/lecture/6658973/path?elice_course_id=768575
GET https://api-course.elice.io/course/768575/curriculum?elice_course_id=768575
GET https://api-dashboard.elice.io/student/8864369/lecture?classroom_id=a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc&course_id=768575&filter_lecture_id=6658973&offset=0&count=1&elice_course_id=768575
GET https://api-course.elice.io/lecture/6658973?elice_course_id=768575
GET https://api-course.elice.io/lecture?filter_parent_lecture_id=6658973&filter_contain_recommend=false&skip=0&count=40&elice_course_id=768575
GET https://api-course.elice.io/lecture?filter_parent_lecture_id=null&filter_contain_recommend=false&skip=0&count=40&elice_course_id=768575
GET https://api-course.elice.io/lecture_page/count?filter_lecture_id=6658973&filter_locator_type=0&elice_course_id=768575
GET https://api-course.elice.io/lecture_page/count?filter_locator_type=0&elice_course_id=768575
GET https://api-course.elice.io/lecture/count?filter_parent_lecture_id=null&filter_contain_recommend=false&elice_course_id=768575
GET https://api-course.elice.io/lecture?filter_parent_lecture_id=null&filter_contain_recommend=false&skip=0&count=40&elice_course_id=768575
GET https://api-course.elice.io/lecture_page/count?filter_locator_type=0&elice_course_id=768575





#409, 403
GET https://api-org.elice.io/portal?skip=0&count=1
GET https://api-classroom.elice.io/classroom/a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc/classroom_ticket/info
GET https://api-classroom.elice.io/classroom/a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc/classroom_ticket/info


0. 학습과목
#200
GET https://api-classroom.elice.io/classroom/a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc/course?skip=0&count=10
GET https://api-classroom.elice.io/classroom/a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc
GET https://api-rest.elice.io/org/qatrack/course/get/?course_id=768575
GET https://api-course.elice.io/helpy/enabled?classroom_id=a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc&elice_course_id=768575
GET https://api-course.elice.io/course/768575?elice_course_id=768575
POST https://api-rest.elice.io/org/qatrack/activity/recent_view/add/








'''

import requests


