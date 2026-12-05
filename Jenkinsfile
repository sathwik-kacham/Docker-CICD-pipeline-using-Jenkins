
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
        sh '''
            docker rm -f flask-test || true

            docker run -d \
                --name flask-test \
                -p 5001:5000 \
                app:latest

            sleep 5

            echo "Checking Flask application..."

            docker logs flask-test

            curl -f http://host.docker.internal:5001/health

            echo "Flask application is healthy!"

            docker rm -f flask-test
        '''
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
