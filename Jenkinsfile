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

        stage('Deploy App') {
            steps {
                // This instantly pulls the saved file and places it as a raw '.env' in your workspace
                configFileProvider([configFile(fileId: 'env-file-lms', targetLocation: '.env')]) {
                    
                    sh 'docker compose -f docker-compose-cicd.yml up -d --build'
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
