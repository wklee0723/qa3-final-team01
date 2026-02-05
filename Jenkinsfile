pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git(
                    url: 'https://kdt-gitlab.elice.io/qa_track/class_03/qa3_final_project/team_01/qa3-final-team01.git',
                    credentialsId: 'git-push-token'
                )
            }
        }

        stage('Build') {
            steps {
                echo 'Building...'
                sh './build.sh'   // 프로젝트 빌드 스크립트
            }
        }

        stage('Test') {
            steps {
                echo 'Running tests...'
                sh './test.sh'    // 테스트 스크립트
            }
        }
    }

    post {
        always {
            echo 'Cleaning up...'
        }
        success {
            echo 'Build Succeeded!'
        }
        failure {
            echo 'Build Failed!'
        }
    }
}
