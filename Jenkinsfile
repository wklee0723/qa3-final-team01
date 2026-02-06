pipeline {
    // 1. Docker 에이전트 대신 any를 사용합니다 (호스트의 Docker CLI 활용)
    agent {
        node {
            label 'built-in'
            // [중요] 기존의 꼬인 워크스페이스를 버리고 '완전히 새로운 경로'를 강제 지정합니다.
            customWorkspace "/var/jenkins_home/workspace/team01_build_new"
        }
    }

    environment {
        PYTHON_ENV = "venv"
    }

    stages {
        stage('Checkout') {
            steps {
                // 1. 소스코드 다운로드
                git(
                    url: 'https://kdt-gitlab.elice.io/qa_track/class_03/qa3_final_project/team_01/qa3-final-team01.git',
                    branch: 'dev',
                    credentialsId: 'git-push-token'
                )
                // 2. 소스가 진짜 있는지 확인
                sh "echo '--- [호스트측 소스 확인] ---' && ls -F"
            }
        }

        // 2. 이 단계에서 Docker 컨테이너를 '직접' 실행하여 그 안에서 테스트를 수행합니다.
        stage('Run Test in Docker') {
            steps {
                sh '''
                RELATIVE_PATH=$(pwd | sed 's|/var/jenkins_home/||')

                # 권한 꼬임 방지 + 캐시 생성 방지 + 필요한 환경 미리 구축된 이미지 사용
                docker run --rm \
                -u $(id -u):$(id -g) \
                -e PYTHONDONTWRITEBYTECODE=1 \
                -v jenkins_home:/var/jenkins_home \
                -w /var/jenkins_home/${RELATIVE_PATH} \
                joyzoursky/python-pytest:3.12 bash -c "
                
                # 1. 라이브러리 설치 (유저 권한이므로 --user 필수)
                pip install --user pytest allure-pytest pyautogui python3-Xlib requests

                # 2. GUI 테스트를 위한 가상 디스플레이 실행 및 테스트
                xvfb-run --server-args='-screen 0 1024x768x24' \
                python3 -m pytest api_automation/tests --alluredir=allure-results || true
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