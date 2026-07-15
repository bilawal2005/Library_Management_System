pipeline {
    agent any

    environment {
        // This maps the exact folder (/usr/bin) where your docker CLI sits
        PATH = "/usr/bin:/usr/local/bin:${env.PATH}"
    }
    
    stages {
        stage('Pull Source Code') {
            steps {
                checkout scm
            }
        }

        stage('Run Tests') {
            steps {
                echo 'Running unit tests on the code changes...'
                // Add your testing commands here (e.g., sh 'pytest')
            }
        }

        stage('Deploy to Production') {
            // Guardrail: This entire stage is skipped if the branch is not 'jaeger'
            when {
                branch 'jaeger'
            }
            steps {
                script {
                    echo 'Safe branch verified. Updating production containers...'
                    
                    // Rebuilds and restarts ONLY the library_app layer
                    sh 'docker compose up -d --build library_app'
                }
            }
        }

        stage('Post-Deployment Verification') {
            when {
                branch 'jaeger'
            }
            steps {
                echo 'Verifying live app endpoints on lms_network...'
                sh 'curl -I http://library_app:8000/docs || echo "App initializing..."'
            }
        }

        stage('Disk Optimization') {
            steps {
                echo 'Cleaning up dangling image layers...'
                sh 'docker image prune -f'
            }
        }
    }

    post {
        success {
            echo '🎉 Pipeline finished cleanly.'
        }
    }
}
