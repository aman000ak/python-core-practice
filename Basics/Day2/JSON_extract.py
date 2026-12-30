# Given API-style JSON data, extract the names of all users.
api_response = {
    "status": "success",
    "users": [
        {"id": 1, "name": "Aarav Sharma", "role": "Developer"},
        {"id": 2, "name": "Priya Verma", "role": "Designer"},
        {"id": 3, "name": "Rohan Gupta", "role": "Manager"},
    ],
}
user_names = [user["name"] for user in api_response["users"]]
print(user_names)
