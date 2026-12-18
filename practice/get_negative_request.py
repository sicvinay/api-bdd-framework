import requests

url = "https://api.github.com/users/invalid-user-987654321xyz"

response = requests.get(url, timeout=10)



print(response)
print(response.status_code)
print(response.json())

assert response.status_code == 404
assert response.json()["message"] == "Not Found"

print("Negative test passed")