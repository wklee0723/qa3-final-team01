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
                    # 1. 상대 경로 계산
                    RELATIVE_PATH=$(pwd | sed 's|/var/jenkins_home/||')

                    # 2. [변경점] 호스트가 아닌 '도커'가 직접 secrets 폴더를 만들고 파일을 복사하게 함
                    # 젠킨스 보관함($AUTH_JSON)을 도커에 마운트해서 직접 안으로 집어넣습니다.
                    docker run --rm \
                    -u root \
                    -v jenkins_home:/var/jenkins_home \
                    -v ${AUTH_JSON}:/tmp/auth_root.json \
                    -w /var/jenkins_home/${RELATIVE_PATH} \
                    python:3.12 bash -c "
                        rm -rf allure-results
                        mkdir -p secrets
                        cp /tmp/auth_root.json secrets/auth_root.json
                        
                        # 3. 환경 구축 및 테스트 실행 (기존과 동일)
                        apt-get update && apt-get install -y xvfb libx11-6 libxext6 libxtst6
                        pip install --no-cache-dir pytest allure-pytest pyautogui python3-Xlib requests
                        
                        xvfb-run --server-args='-screen 0 1024x768x24' \
                        python3 -m pytest api_automation/tests --alluredir=allure-results || true
                        
                        # 4. 마지막에 권한을 777로 확 풀어버려서 젠킨스가 리포트를 긁어갈 수 있게 함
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