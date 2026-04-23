pipeline {
    agent any
    
    environment {
        GEMINI_API_KEY = credentials('gemini-api-key')
    }
    
    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        
        stage('Setup') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }
        
        stage('Security Scan') {
            steps {
                sh 'bandit -r . -f json -o security.json'
            }
        }
        
        stage('Generate Tests') {
            steps {
                sh 'python scripts/generate_tests.py'
            }
        }
        
        stage('Run Tests') {
            steps {
                sh 'pytest --junitxml=test-results.xml'
            }
        }
        
        stage('Generate Report') {
            steps {
                publishHTML([
                    reportDir: '.',
                    reportFiles: 'security.json',
                    reportName: 'Security Report'
                ])
                junit 'test-results.xml'
            }
        }
    }
    
    post {
        always {
            cleanWs()
        }
        success {
            echo 'Pipeline executed successfully!'
        }
        failure {
            echo 'Pipeline failed. Check logs.'
        }
    }
}