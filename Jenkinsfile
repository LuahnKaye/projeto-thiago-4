pipeline {
    agent any

    stages {
        stage('Copiar Codigo') {
            steps {
                echo 'Copiando arquivos de teste do volume mapeado...'
                sh 'cp -r /app/* .'
            }
        }
        
        stage('Preparacao') {
            steps {
                echo 'Configurando o ambiente Python...'
                sh '''
                python3 -m venv venv
                . venv/bin/activate
                pip install -r requirements.txt
                '''
            }
        }
        
        stage('Executar Testes (Selenium + Docker)') {
            steps {
                echo 'Rodando os testes no container do Selenium...'
                sh '''
                . venv/bin/activate
                pytest test_luahn.py -s -v
                '''
            }
        }
    }

    post {
        always {
            echo '===================================='
            echo 'Teste executado por Luahn finalizado'
            echo '===================================='
        }
    }
}
