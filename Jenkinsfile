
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
