
pipeline {

    agent any

    environment {
        GEMINI_MODEL = 'gemini-3.8-flash'
        APP_NAME = 'aiops-demo'
    }

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/sadhixmoiz14-coder/ai-self-healing-devops.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Test and Gemini AI Recovery') {

            steps {

                withCredentials([
                    string(
                        credentialsId: 'gemini-api-key',
                        variable: 'GEMINI_API_KEY'
                    )
                ]) {

                    sh '''
                        set +e

                        echo "Running initial tests..."

                        .venv/bin/pytest -q > test.log 2>&1

                        RESULT=$?

                        if [ "$RESULT" -eq 0 ]; then
                            echo "Initial tests passed"
                            cat test.log
                            exit 0
                        fi

                        echo "BUILD FAILURE DETECTED"

                        cat test.log

                        echo "Sending logs to Google Gemini..."

                        .venv/bin/python ai_repair.py test.log

                        echo "Running final validation..."

                        .venv/bin/pytest -v
                    '''
                }
            }
        }

        stage('Docker Build') {
            steps {
                sh '''
                    docker build -t aiops-demo:${BUILD_NUMBER} .
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f aiops-demo || true

                    docker run -d \
                    --name aiops-demo \
                    -p 8081:5000 \
                    aiops-demo:${BUILD_NUMBER}

                    sleep 3

                    curl -f http://localhost:8081/
                    curl -f http://localhost:8081/total
                '''
            }
        }
    }

    post {
        success {
            echo 'GEMINI AI SELF HEALING PIPELINE SUCCESSFUL!'
        }

        failure {
            echo 'AI could not recover the pipeline. Manual investigation required.'
        }
    }
}
