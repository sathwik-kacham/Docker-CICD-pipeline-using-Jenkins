
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Pulling source code from GitHub'
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image'
                sh 'docker build -t app:latest .'
            }
        }

        stage('Test') {
            steps {
                echo 'Running application container for testing'
                sh 'docker run --rm app:latest'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploying application'

                sh '''
                docker stop app || true
                docker rm app || true

                docker run -d \
                    --name app \
                    -p 5000:5000 \
                    app:latest
                '''
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed!'
        }
    }
}
