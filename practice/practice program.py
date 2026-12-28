import requests

try:
    response = requests.get(
        "http://127.0.0.1:1/users",
        timeout=5
    )
    print("A")
    response.raise_for_status()

except requests.exceptions.ConnectionError as e:
    print("B")
    print("Exception type:", type(e).__name__)
    print("Exception message:", e)

except requests.exceptions.Timeout:
    print("C")

finally:
    print("D")

print("E")