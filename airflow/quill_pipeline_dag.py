import time
from datetime import datetime

import boto3
from airflow.sdk import DAG, task

REGION = "eu-north-1"


@task
def run_glue_job(job_name):
    glue = boto3.client("glue", region_name=REGION)
    run_id = glue.start_job_run(JobName=job_name)["JobRunId"]
    print(f"Started {job_name}: {run_id}")

    while True:
        state = glue.get_job_run(JobName=job_name, RunId=run_id)["JobRun"]["JobRunState"]
        print(f"{job_name}: {state}")
        if state == "SUCCEEDED":
            return run_id
        if state in ("FAILED", "ERROR", "TIMEOUT", "STOPPED"):
            raise Exception(f"{job_name} ended with state {state}")
        time.sleep(30)


with DAG(
    dag_id="quill_pipeline",
    start_date=datetime(2026, 12, 1),
    schedule=None,
    catchup=False,
) as dag:
    bronze = run_glue_job.override(task_id="bronze")("quill_bronze_nb")
    silver = run_glue_job.override(task_id="silver")("quill_silver_nb")
    gold = run_glue_job.override(task_id="gold")("quill_gold_nb")

    bronze >> silver >> gold
