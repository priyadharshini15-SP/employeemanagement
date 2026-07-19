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

                bat '"C:\\Users\\ELCOT\\AppData\\Local\\Python\\bin\\python.exe" employee.py'

            }

        }

        stage('Test') {

            steps {

                bat '"C:\\Users\\ELCOT\\AppData\\Local\\Python\\bin\\python.exe" -m unittest test_employee.py'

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