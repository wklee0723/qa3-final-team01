pipeline {
    agent {
        docker {
            image 'python:3.12-slim'
            args '-u root'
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
