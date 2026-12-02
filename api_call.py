# python -m pip install requests
import requests

url = "https://api.github.com"
resp = requests.get(url, timeout=10)

print(resp.status_code) # Output: 200
print(resp.json().get("current_user_url")) # Output: https://api.github.com/user