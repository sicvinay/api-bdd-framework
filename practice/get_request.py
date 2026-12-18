import requests

url = "https://api.github.com/users/sicvinay"

response = requests.get(url, timeout=10)

print(response)
print(type(response))
print(response.status_code)

print(response.text)
print(type(response.text))

print(response.json())
print(type(response.json()))


data = response.json()
print("##############################################################################")

print(data["login"])
print(data["id"])
print(data["public_repos"])
print(data["followers"])

print("##############################################################################")

assert response.status_code == 200
assert data["login"] == "sicvinay"
assert data["type"] == "User"
assert data["id"] > 0

print("All validations passed")
print("##############################################################################")

print(response.headers)
print(type(response.headers))

print(response.headers.get("Content-Type"))
print(response.headers.get("X-RateLimit-Limit"))
print(response.headers.get("X-RateLimit-Remaining"))
print(response.headers["Content-Type"])

assert "application/json" in response.headers["Content-Type"]

print("Header validation passed")

print("##############################################################################")

print(response.elapsed)
print(type(response.elapsed))

print(response.elapsed.total_seconds())
print(type(response.elapsed.total_seconds()))

print("##############################################################################")

response_time = response.elapsed.total_seconds()

assert response_time < 2, "Response time exceeded 2 seconds"

print("Response time validation passed")