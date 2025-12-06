export AIRFLOW_HOME=$(pwd)
export AIRFLOW__DATABASE__SQL_ALCHEMY_CONN="sqlite:///$AIRFLOW_HOME/airflow.db"
export AIRFLOW__CORE__EXECUTION_API_SERVER_URL=http://localhost:8082/execution/
echo "Current airflow home is: $AIRFLOW_HOME"
export AIRFLOW__WEBSERVER__WEB_SERVER_PORT=8082
export AIRFLOW__CORE__LOAD_EXAMPLES=False
airflow standalone
