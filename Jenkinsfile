
pipeline {
    agent any

    environment {
        IMAGE_NAME = 'fouziya02/devops-cicd-pipeline'
        KUBECONFIG = '/var/lib/jenkins/.kube/config'
    }

    options {
        timestamps()
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Fetching application source code'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Installing Python dependencies'

                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install -r requirements.txt'
            }
        }

        stage('Test') {
            steps {
                echo 'Running automated tests'

                sh '.venv/bin/python -m unittest discover -s tests -v'
            }
        }

        stage('Docker Build') {
            steps {
                echo 'Building Docker image'

                sh '''
                    docker build \
                    -t $IMAGE_NAME:$BUILD_NUMBER \
                    -t $IMAGE_NAME:latest .
                '''
            }
        }

        stage('Docker Push') {
            steps {
                echo 'Publishing image to Docker Hub'

                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-creds',
                        usernameVariable: 'DOCKERHUB_USERNAME',
                        passwordVariable: 'DOCKERHUB_TOKEN'
                    )
                ]) {
                    sh '''
                        set +x
                        echo "$DOCKERHUB_TOKEN" | docker login \
                        -u "$DOCKERHUB_USERNAME" --password-stdin

                        docker push $IMAGE_NAME:$BUILD_NUMBER
                        docker push $IMAGE_NAME:latest

                        docker logout
                    '''
                }
            }
        }

        stage('Kubernetes Deploy') {
            steps {
                echo 'Deploying application to Kubernetes'

                sh '''
                    kubectl config current-context

                    kubectl set image deployment/devops-cicd-deployment \
                    flask-app=$IMAGE_NAME:$BUILD_NUMBER

                    kubectl rollout status deployment/devops-cicd-deployment \
                    --timeout=180s

                    kubectl get deployments
                    kubectl get pods
                '''
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check Console Output.'
        }
    }
}
         
