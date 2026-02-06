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
                // 1. 'auth-root-json'이라는 ID로 저장된 credential을 'AUTH_JSON'이라는 변수(경로)로 가져옵니다.
                withCredentials([file(credentialsId: 'auth-root-json', variable: 'AUTH_JSON')]) {
                    sh '''
                    RELATIVE_PATH=$(pwd | sed 's|/var/jenkins_home/||')

                    # 파일을 복사할 폴더 생성
                    mkdir -p secrets

                    # 2. 젠킨스 금고에 있는 파일을 프로젝트 내부의 secrets/ 폴더로 복사
                    cp $AUTH_JSON secrets/auth_root.json

                    docker run --rm \
                    -u root \
                    -e PYTHONDONTWRITEBYTECODE=1 \
                    -v jenkins_home:/var/jenkins_home \
                    -w /var/jenkins_home/${RELATIVE_PATH} \
                    python:3.12 bash -c "
                    apt-get update && apt-get install -y xvfb libx11-6 libxext6 libxtst6
                    
                    # 3. 라이브러리 설치 및 테스트 실행
                    pip install --no-cache-dir pytest allure-pytest pyautogui python3-Xlib requests
                    xvfb-run --server-args='-screen 0 1024x768x24' \
                    python3 -m pytest api_automation/tests --alluredir=allure-results || true

                    # [추가] 생성된 파일들의 권한을 젠킨스 유저(1000)에게 돌려줌
                    chown -R 1000:1000 allure-results
                    "
                    '''
                }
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