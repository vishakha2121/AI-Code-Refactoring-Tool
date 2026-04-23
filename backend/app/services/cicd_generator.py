from jinja2 import Template
from typing import Dict

class CICDGenerator:
    """Generate CI/CD pipeline configurations"""
    
    def generate_pipeline(self, platform: str, language: str, test_command: str) -> str:
        """Generate pipeline config for specified platform"""
        
        if platform == "github_actions":
            return self._generate_github_actions(language, test_command)
        elif platform == "jenkins":
            return self._generate_jenkins(language, test_command)
        else:
            return f"# Unsupported platform: {platform}"
    
    def _generate_github_actions(self, language: str, test_command: str) -> str:
        """Generate GitHub Actions workflow"""
        
        template = Template("""
name: CI/CD Pipeline

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Setup {{ language }}
      uses: actions/setup-{{ language }}@v4
      with:
        {{ language }}-version: '3.11'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    
    - name: Run security scan
      run: |
        pip install bandit
        bandit -r . -f json -o security_report.json
    
    - name: Run tests
      run: |
        {{ test_command }}
    
    - name: Upload reports
      uses: actions/upload-artifact@v3
      if: always()
      with:
        name: test-reports
        path: |
          security_report.json
          pytest.xml
  
  security:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    - name: Dependency scan
      run: |
        pip install safety
        safety check --json > dependency_report.json
""")
        
        return template.render(language=language, test_command=test_command)
    
    def _generate_jenkins(self, language: str, test_command: str) -> str:
        """Generate Jenkins pipeline"""
        
        template = Template("""
pipeline {
    agent any
    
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
                sh '''
                    pip install bandit
                    bandit -r . -f json -o security_report.json
                '''
            }
        }
        
        stage('Test') {
            steps {
                sh '{{ test_command }}'
            }
        }
        
        stage('Report') {
            steps {
                publishHTML([
                    reportDir: '.',
                    reportFiles: 'security_report.json',
                    reportName: 'Security Report'
                ])
            }
        }
    }
    
    post {
        always {
            cleanWs()
        }
    }
}
""")
        
        return template.render(language=language, test_command=test_command)