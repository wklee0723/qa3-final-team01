pipeline {
    // 1. Docker 에이전트 대신 any를 사용합니다 (호스트의 Docker CLI 활용)
    agent any

    environment {
        PYTHON_ENV = "venv"
    }

    stages {
        stage('Clean Workspace') {
            steps {
                deleteDir()
            }
        }

        stage('Checkout') {
            steps {
                git(
                    url: 'https://kdt-gitlab.elice.io/qa_track/class_03/qa3_final_project/team_01/qa3-final-team01.git',
                    branch: 'dev',
                    credentialsId: 'git-push-token'
                )
            }
        }

        // 2. 이 단계에서 Docker 컨테이너를 '직접' 실행하여 그 안에서 테스트를 수행합니다.
        stage('Run Test in Docker') {
            steps {
                sh '''
                docker run --rm \
                -u root \
                -v ${WORKSPACE}:/app \
                -w /app \
                python:3.12-slim bash -c "
                # 1. 일단 뭐가 어디 있는지 다 보여줘 (디버깅)
                echo '--- [현재 위치 확인] ---' && pwd && \
                echo '--- [전체 파일 목록 확인] ---' && ls -F && \
                
                # 2. 만약 api_automation 폴더가 보인다면 그 안을 확인
                echo '--- [api_automation 내부 확인] ---' && \
                ls -R | grep -A 5 'api_automation' || echo 'api_automation 폴더 없음' && \
                
                # 3. 환경 구축
                apt-get update && apt-get install -y xvfb libx11-6 libxcomposite1 libasound2 && \
                pip install --upgrade pip && \
                pip install pytest allure-pytest pyautogui python3-Xlib requests && \
                
                # 4. 유연하게 실행 (폴더를 못 찾을 경우를 대비해 루트에서 검색 실행)
                xvfb-run --server-args='-screen 0 1024x768x24' \
                pytest . --alluredir=allure-results || true
                "
                '''
            }
        }

        stage('Allure Report') {
            steps {
                // 'allure'는 위 Tools 설정에서 정한 Name과 일치해야 합니다.
                script {
                    allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
                }
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'allure-results/**', allowEmptyArchive: true
        }
        success {
            echo "Build succeeded 🎉"
        }
        failure {
            echo "Build failed 😢"
        }
    }
}