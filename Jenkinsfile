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
                # 1. 시스템 의존성 설치
                apt-get update && apt-get install -y xvfb libx11-6 libxcomposite1 libasound2 && \
                
                # 2. 패키지 설치
                pip install --upgrade pip && \
                pip install pytest allure-pytest pyautogui python3-Xlib requests && \
                
                # 3. 경로 및 파일 확인 (디버깅용)
                echo '--- [구조 확인] ---' && \
                ls -d api_automation/tests && \
                
                # 4. 테스트 실행
                # api_automation/tests 폴더를 직접 지정하여 테스트 수집을 강제합니다.
                xvfb-run --server-args='-screen 0 1024x768x24' \
                pytest api_automation/tests --alluredir=allure-results || true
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