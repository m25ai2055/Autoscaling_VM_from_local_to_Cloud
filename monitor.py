import psutil
import time
import os

THRESHOLD = 75

while True:
    cpu_usage = psutil.cpu_percent(interval=5)

    print("CPU Usage:", cpu_usage)

    if cpu_usage > THRESHOLD:
        print("CPU above 75%! Launching GCP VM...")

        os.system(
        "gcloud compute instances create autoscale-vm "
        "--zone=asia-south1-a "
        "--machine-type=e2-micro "
        "--image-family=ubuntu-2204-lts "
        "--image-project=ubuntu-os-cloud"
        )

        break

    time.sleep(10)
