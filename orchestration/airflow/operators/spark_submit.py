from airflow.models.baseoperator import BaseOperator
import subprocess
import logging


class SparkSubmitOperator(BaseOperator):

    def __init__(self, application, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.application = application


    def execute(self, context):

        command = f"spark-submit {self.application}"

        logging.info(f"Executing Spark job: {command}")

        process = subprocess.Popen(
            command,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

        stdout, stderr = process.communicate()

        if process.returncode != 0:

            logging.error(stderr.decode())

            raise Exception("Spark job failed")

        logging.info(stdout.decode())