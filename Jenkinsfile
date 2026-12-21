pipeline {
    agent any

    environment {
        PYTHON = 'C:\\Users\\TamilarasanVasu\\AppData\\Local\\Programs\\Python\\Python313\\python.exe'
    }

    stages {
        stage('Python Version') {
            steps {
                bat '"%PYTHON%" --version'
            }
        }

        stage('Create Virtual Environment') {
            steps {
                bat '"%PYTHON%" -m venv .venv'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '.venv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }

        stage('Build') {
            steps {
                bat '.venv\\Scripts\\python.exe -m compileall -q app.py'
            }
        }

        stage('Test') {
            steps {
                bat '.venv\\Scripts\\python.exe -m pip check'
                bat '.venv\\Scripts\\python.exe -m pytest -v'
            }
        }
    }

    post {
        success {
            echo 'Infrastructure Monitoring Dashboard pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed!'
        }
    }
}
