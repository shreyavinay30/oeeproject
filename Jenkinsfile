
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Trivy Scan') {
            steps {
                bat '''
                    docker run --rm ^
                    -v /var/run/docker.sock:/var/run/docker.sock ^
                    aquasec/trivy:0.77.0 image ^
                    --format json ^
                    --output /tmp/trivy-report.json ^
                    oee-app:latest
                '''
            }
            post {
                always {
                    bat '''
                        docker cp oee-container:/tmp/trivy-report.json trivy-report.json
                    '''
                    archiveArtifacts artifacts: 'trivy-report.json',
                                     allowEmptyArchive: true
                }
            }
        }

        stage('OWASP ZAP Scan') {
            steps {
                bat '''
                    if not exist reports mkdir reports

                    docker run --rm ^
                    -v "%cd%\\reports:/zap/wrk/:rw" ^
                    zaproxy/zap-stable ^
                    zap-baseline.py ^
                    -t http://host.docker.internal:5000 ^
                    -r zap-report.html ^
                    -I
                '''
            }
            post {
                always {
                    archiveArtifacts artifacts: 'reports/zap-report.html',
                                     allowEmptyArchive: true
                }
            }
        }
    }
}
