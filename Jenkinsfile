pipeline {

    agent any

    stages {

        stage('Checkout') {

            steps {

                echo 'Downloading Employee Project'

            }

        }

        stage('Build') {

            steps {

                bat 'python employee.py'

            }

        }

        stage('Test') {

            steps {

                bat 'python -m unittest test_employee.py'

            }

        }

        stage('Deploy') {

            steps {

                bat 'if not exist D:\\EmployeeDeployment mkdir D:\\EmployeeDeployment'

                bat 'copy employee.py D:\\EmployeeDeployment'

                echo 'Deployment Completed'

            }

        }

    }

}