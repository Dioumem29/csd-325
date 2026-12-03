import requests
import json

try:
    response = requests.get(
        "http://api.open-notify.org/astros.json",
        timeout=30
    )

    print("Connection status:", response.status_code)

    response.raise_for_status()

    data = response.json()

    print(json.dumps(data, indent=4))

except requests.exceptions.RequestException as error:
    print("Connection error:", error)
