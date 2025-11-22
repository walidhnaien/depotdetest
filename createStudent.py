import requests

# URL of your local endpoint
url = "http://localhost:8080/registerStudent"

# Data to send in the POST request (example payload — adapt to your API requirements)
payload = {
       
        "name": "med salah",
        "address": "tunis",
        "percentage": 90
    }

# Optional headers if needed (e.g. for JSON)
headers = {
    "Content-Type": "application/json"
}

# Send the POST request
response = requests.post(url, json=payload, headers=headers)

# Print the response for debugging
print("Status Code:", response.status_code)
print("Response Body:", response.text)
