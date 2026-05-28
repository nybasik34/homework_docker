import requests
import time
import sys

WEB_APP_URL = "http://web-app:5000"

print("Client ready I will check for 10 seconds", flush=True)

while True:
    try:
        answer = requests.get(WEB_APP_URL)
        print(f"ALL GOOD! Answer: {answer.json()}", flush=True)
    except Exception as e:
        print(f"DOES NOT WORKING! I can not connect to the web application: {e}", flush=True)

    time.sleep(10)
