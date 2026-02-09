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
                    branch: env.gitlabTargetBranch ?: env.gitlabBranch ?: 'master',
                    credentialsId: 'git-push-token'
                )
                sh "echo '--- [현재 체크아웃된 브랜치: ${env.gitlabBranch}] ---'"
                sh "ls -F"
            }
        }

        stage('Run Test in Docker') {
            steps {
                withCredentials([file(credentialsId: 'auth-root-json', variable: 'AUTH_JSON')]) {
                    sh '''
                    # 1. Jenkins 호스트에서 secrets 초기화
                    rm -rf secrets
                    mkdir -p secrets

                    # 2. 인증키 덮어쓰기
                    cp -f ${AUTH_JSON} secrets/auth_root.json

                    # 3. allure-results 초기화
                    rm -rf allure-results
                    mkdir -p allure-results

                    # 4. 상대 경로 계산
                    RELATIVE_PATH=$(pwd | sed 's|/var/jenkins_home/||')

                    # 5. Docker 실행
                    docker run --rm \
                        -u root \
                        -v jenkins_home:/var/jenkins_home \
                        -w /var/jenkins_home/${RELATIVE_PATH} \
                        python:3.12 bash -c "
                            # 컨테이너 내부에서도 secrets 폴더 초기화
                            rm -rf secrets
                            mkdir -p secrets
                            cp -f /var/jenkins_home/${RELATIVE_PATH}/secrets/auth_root.json secrets/auth_root.json

                            # 필요한 패키지 설치
                            apt-get update && apt-get install -y xvfb libx11-6 libxext6 libxtst6
                            pip install --no-cache-dir pytest allure-pytest pyautogui python3-Xlib requests

                            # 테스트 실행
                            xvfb-run --server-args='-screen 0 1024x768x24' \
                            python3 -m pytest api_automation/tests --alluredir=allure-results || true

                            # 권한 설정
                            chmod -R 777 allure-results secrets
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