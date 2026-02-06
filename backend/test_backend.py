import requests
import json
import time

url = "http://127.0.0.1:8000/analyze-url"
# payload = {"url": "https://www.ferrari.com/"} # Blocked
payload = {"url": "https://www.example.com/"}
headers = {"Content-Type": "application/json"}

print(f"Testing {url} with {payload['url']}...")
start_time = time.time()
try:
    response = requests.post(url, json=payload, headers=headers, timeout=30)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
print(f"Time taken: {time.time() - start_time:.2f} seconds")
