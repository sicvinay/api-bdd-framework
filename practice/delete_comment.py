import os
import requests
from dotenv import load_dotenv


load_dotenv()

issue_number = 5
url = f"https://api.github.com/repos/sicvinay/api-automation-sandbox/issues/{issue_number}/comments"
payload = {
    "body": "This is an API automation test comment."
}

token = os.getenv("GITHUB_TOKEN")

headers = {
    "Authorization" : f"Bearer {token}"
}
assert token, "GitHub token is missing"

response = requests.post(url, headers=headers, timeout=10, json=payload)
print(response)
assert response.status_code == 201
data = response.json()
comment_id = data["id"]
print("Created comment ID:", comment_id)
print("Comment body:", data["body"])
assert data["body"] == payload["body"]


geturl = f"https://api.github.com/repos/sicvinay/api-automation-sandbox/issues/comments/{comment_id}"

response2 = requests.get(geturl, headers=headers, timeout=10)
print(response2)
assert response2.status_code == 200
data2 = response2.json()
print("Comment ID:", data2["id"])
print("Comment body:", data2["body"])
assert data2["body"] == payload["body"]

print("id and body validated")

delete_response=requests.delete(geturl,headers=headers, timeout=10)
print(delete_response)
assert delete_response.status_code == 204
assert len(delete_response.content) == 0
print("delete success")

print("###################################################################")
response3 = requests.get(geturl, headers=headers, timeout=10)
print(response3)
assert response3.status_code == 404
data3 = response3.json()
print(data3)
print(f"{comment_id} {data3['message']}")
assert data3["message"] == "Not Found"