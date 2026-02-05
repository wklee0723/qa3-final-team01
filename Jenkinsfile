pipeline {
    agent {
        docker {
            image 'python:3.12-slim'
            args '-u root' // 필요시 root 권한
        }
    }

    environment {
        PYTHON_ENV = "venv"
    }

    options {
        timestamps()
    }

    stages {
        stage('Clean Workspace') {
            steps {
                deleteDir() // 기존 workspace 초기화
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

        stage('Setup Python') {
            steps {
                sh '''
                # Python3, venv, pip 설치 (Ubuntu/Debian 기준)
                if ! command -v python3 >/dev/null 2>&1; then
                    echo "Python3 not found. Installing..."
                    apt-get update
                    apt-get install -y python3 python3-venv python3-pip
                else
                    echo "Python3 already installed."
                fi
                python3 --version
                pip3 --version
                '''
            }
        }

        stage('Install dependencies') {
            steps {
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
            post {
                always {
                    echo "Pytest stage finished (success or fail)"
                }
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
            echo "Build finished"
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
