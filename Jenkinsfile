pipeline {
    // 1. 노드 라벨을 'master'에서 'built-in'으로 수정 (빌드 대기 현상 해결)
    agent {
        node {
            label 'built-in'
            customWorkspace "/var/jenkins_home/workspace/team01_build_new"
        }
    }

    environment {
        PYTHON_ENV = "venv"
    }

    stages {
        stage('Checkout') {
            steps {
                // 소스코드 다운로드
                git(
                    url: 'https://kdt-gitlab.elice.io/qa_track/class_03/qa3_final_project/team_01/qa3-final-team01.git',
                    branch: 'dev',
                    credentialsId: 'git-push-token'
                )
                sh "echo '--- [호스트측 소스 확인] ---' && ls -F"
            }
        }

        stage('Run Test in Docker') {
            steps {
                sh '''
                RELATIVE_PATH=$(pwd | sed 's|/var/jenkins_home/||')

                # 1. 이미지: python 공식 이미지 사용 (절대 안 깨짐)
                # 2. 권한: -u root로 변경 (패키지 설치 가능하게)
                docker run --rm \
                -u root \
                -e PYTHONDONTWRITEBYTECODE=1 \
                -v jenkins_home:/var/jenkins_home \
                -w /var/jenkins_home/${RELATIVE_PATH} \
                python:3.12 bash -c "
                
                # 3. GUI 필수 라이브러리 설치 (이게 없으면 pyautogui 실패함)
                apt-get update && apt-get install -y xvfb libx11-6 libxext6 libxtst6

                # 4. 파이썬 라이브러리 설치
                pip install --no-cache-dir pytest allure-pytest pyautogui python3-Xlib requests

                # 5. 테스트 실행
                xvfb-run --server-args='-screen 0 1024x768x24' \
                python3 -m pytest api_automation/tests --alluredir=allure-results || true
                "
                '''
            }
        }

        stage('Allure Report') {
            steps {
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