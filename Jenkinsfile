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
                    # 1. 기존에 root 권한으로 생성되어 꼬인 폴더가 있다면 강제로 삭제
                    # (일반 rm -rf로 안될 경우를 대비해 도커를 활용해 삭제합니다)
                    docker run --rm -v $(pwd):/work -w /work busybox rm -rf secrets/auth_root.json
                    
                    RELATIVE_PATH=$(pwd | sed 's|/var/jenkins_home/||')
                    
                    # 2. 폴더 다시 만들고 파일 복사
                    mkdir -p secrets
                    cp $AUTH_JSON secrets/auth_root.json

                    # 3. 테스트 실행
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
                    
                    # [중요] 다음 빌드와 Allure 리포트를 위해 권한을 젠킨스 유저(1000)로 변경
                    chown -R 1000:1000 allure-results secrets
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