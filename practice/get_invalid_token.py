import os
import requests
# from dotenv import load_dotenv
#
# load_dotenv()

token = "invalid_test_token"

assert token, "GitHub token is missing"

url = "https://api.github.com/user"

headers = {
    "Authorization" : f"Bearer {token}"
}

response = requests.get(url, headers=headers, timeout=10)

assert response.status_code == 401


data = response.json()

assert data["message"] == "Bad credentials"

print("Response:", data)
print("Negative authentication test passed")

# print(data["error"])

# print(data.get("error"))

# print(data.get("error", "Unknown error"))