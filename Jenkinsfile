pipeline {
    agent {
        docker {
            image 'python:3.12-slim'
            // 컨테이너 내부에서 root 권한으로 실행하여 권한 문제를 방지합니다.
            args '-u root'
        }
    }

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

        stage('Setup Python Environment') {
            steps {
                // 서버에 직접 설치된 python3를 사용하여 venv 생성
                sh '''
                python3 -m venv ${PYTHON_ENV}
                . ${PYTHON_ENV}/bin/activate
                pip install --upgrade pip
                pip install pytest allure-pytest pyautogui python3-Xlib requests
                '''
            }
        }

        stage('Run Pytest') {
            steps {
                sh '''
                . ${PYTHON_ENV}/bin/activate
                pytest --alluredir=allure-results || true
                '''
            }
        }

        stage('Allure Report') {
            steps {
                allure includeProperties: false, results: [[path: 'allure-results']]
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'allure-results/**', allowEmptyArchive: true
        }
        success { echo "Build succeeded 🎉" }
        failure { echo "Build failed 😢" }
    }
}