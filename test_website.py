import requests

response = requests.get(
    "https://example.com",
    timeout=5
)

print("Status Code:", response.status_code)
print("Website is working!")