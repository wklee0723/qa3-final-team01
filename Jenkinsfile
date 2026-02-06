pipeline {
    // 1. Docker 에이전트 대신 any를 사용합니다 (호스트의 Docker CLI 활용)
    agent any

    environment {
        PYTHON_ENV = "venv"
    }

    stages {
        stage('Clean Workspace') {
            steps {
                // 1. root 권한으로 생성된 파일들까지 지우기 위해 docker를 활용합니다.
                sh "docker run --rm -v ${WORKSPACE}:/app -w /app alpine sh -c 'rm -rf * .[^.]*'"
                // 2. 남은 찌꺼기 정리
                deleteDir()
            }
        }

        stage('Checkout') {
            steps {
                // 1. 소스코드 다운로드
                git(
                    url: 'https://kdt-gitlab.elice.io/qa_track/class_03/qa3_final_project/team_01/qa3-final-team01.git',
                    branch: 'dev',
                    credentialsId: 'git-push-token'
                )
                // 2. 소스가 진짜 있는지 확인 (여기서 안 보이면 Checkout 문제)
                sh "echo '--- [호스트측 소스 확인] ---' && ls -F"
            }
        }

        // 2. 이 단계에서 Docker 컨테이너를 '직접' 실행하여 그 안에서 테스트를 수행합니다.
        stage('Run Test in Docker') {
            steps {
                withCredentials([file(credentialsId: 'auth-root-json', variable: 'AUTH_JSON')]) {
                    sh '''
                    # 1. 현재 워크스페이스의 상대 경로를 추출합니다.
                    # 컨테이너 안에서는 /var/jenkins_home/workspace/team01_build 이지만
                    # 실제 데이터는 jenkins_home 볼륨의 /workspace/team01_build 에 있습니다.
                    
                    RELATIVE_PATH=$(pwd | sed 's|/var/jenkins_home/||')

                    docker run --rm \
                    -u root \
                    -v jenkins_home:/var/jenkins_home \
                    -w /var/jenkins_home/${RELATIVE_PATH} \
                    python:3.12-slim bash -c "
                    echo '--- [컨테이너 내부 소스 재확인] ---' && ls -F && \
                    
                    apt-get update && apt-get install -y xvfb libx11-6 libxcomposite1 libasound2 && \
                    pip install --upgrade pip && \
                    pip install pytest allure-pytest pyautogui python3-Xlib requests && \
                    
                    xvfb-run --server-args='-screen 0 1024x768x24' \
                    pytest api_automation/tests --alluredir=allure-results || true
                    "
                    '''
                }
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