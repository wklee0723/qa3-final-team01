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
                withCredentials([file(credentialsId: 'auth-root-json', variable: 'AUTH_JSON')]) {
                    sh '''
                    # 1. Root가 잠가버린 폴더를 다시 Jenkins(1000) 소유로 강제 변경 (이게 핵심)
                    # 만약 폴더가 없어도 에러 안 나게 || true 처리
                    docker run --rm -v $(pwd):/work -w /work busybox chown -R 1000:1000 . || true

                    # 2. 이제 권한이 풀렸으니 파일 복사가 됩니다.
                    RELATIVE_PATH=$(pwd | sed 's|/var/jenkins_home/||')
                    mkdir -p secrets
                    cp $AUTH_JSON secrets/auth_root.json

                    # 3. 테스트 실행 (아까처럼 돌아갑니다)
                    docker run --rm \
                    -u root \
                    -e PYTHONDONTWRITEBYTECODE=1 \
                    -v jenkins_home:/var/jenkins_home \
                    -w /var/jenkins_home/${RELATIVE_PATH} \
                    python:3.12 bash -c "
                    apt-get update && apt-get install -y xvfb libx11-6 libxext6 libxtst6
                    pip install --no-cache-dir pytest allure-pytest pyautogui python3-Xlib requests
                    
                    xvfb-run --server-args='-screen 0 1024x768x24' \
                    python3 -m pytest api_automation/tests --alluredir=allure-results || true
                    
                    # 4. 마지막에 다시 권한을 풀어줘야 다음 빌드가 안 꼬임
                    chown -R 1000:1000 .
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