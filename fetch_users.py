import requests

# I used requests library to call the public API
url = "https://jsonplaceholder.typicode.com/users"

try:
    # Sending GET request to fetch user data
    response = requests.get(url)

    # Check if the response was successful
    if response.status_code == 200:
        users = response.json()

        # If the list is empty, show a message
        if not users:
            print("No users found.")
        else:
            # Loop through each user and display their details
            for i, user in enumerate(users, start=1):
                name = user.get("name")
                username = user.get("username")
                email = user.get("email")
                city = user.get("address", {}).get("city")

                print(f"User {i}:")
                print(f"  Name: {name}")
                print(f"  Username: {username}")
                print(f"  Email: {email}")
                print(f"  City: {city}")
                print("-" * 30)

            # Bonus part – show users whose city starts with 'S'
            print("\nUsers whose city name starts with 'S':")
            print("-" * 35)
            for user in users:
                city = user.get("address", {}).get("city", "")
                if city.lower().startswith('s'):
                    print(f"{user['name']} from {city}")

    else:
        print(f"Failed to fetch data. Status Code: {response.status_code}")

except requests.exceptions.RequestException as e:
    print("Error occurred while connecting to the API:", e)
