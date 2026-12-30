import requests
import json

# API URL
url = "https://jsonplaceholder.typicode.com/users"

try:
    # Send GET request
    response = requests.get(url, timeout=15)

    # Check response status
    response.raise_for_status()

    # Convert JSON response into Python data
    users = response.json()

    print("\n===== USER INFORMATION =====")

    for user in users:
        print("\nUser ID:", user["id"])
        print("Name:", user["name"])
        print("Email:", user["email"])
        print("City:", user["address"]["city"])

    # Save API response as JSON
    with open("output/api_users.json", "w") as file:
        json.dump(users, file, indent=4)

    print("\nAPI data saved successfully!")

except requests.exceptions.RequestException as error:
    print("API Error:", error)

except (ValueError, KeyError) as error:
    print("Data processing error:", error)