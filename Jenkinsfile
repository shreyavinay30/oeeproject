
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Trivy Scan') {
            steps {
                bat '''
                    docker save oee-app:latest -o oee-app.tar

                    docker run --rm ^
                    -v "%cd%:/work" ^
                    aquasec/trivy:0.77.0 image ^
                    --input /work/oee-app.tar ^
                    --timeout 15m ^
                    --format json ^
                    --output /work/trivy-report.json
                '''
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
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'trivy-report.json,reports/zap-report.html',
                             allowEmptyArchive: true
        }
    }
}
