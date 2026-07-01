import requests
def get_user(username):
    response = requests.get(f"https://api.github.com/users/{username}")
    if response.status_code == 200:
        data = response.json()
        print("Name:", data["name"])
        print("Bio:", data["bio"])
        print("Followers:", data["followers"])
        print("Following:", data["following"])
        print("Public Repos:", data["public_repos"])
        print("Joined:", data["created_at"])
    elif response.status_code==404:
        print("User not found")
    else:
        print(f"Unexpected code:{response.status_code}")

while True:
    option=input("Enter username(or q for quit):")
    if option == 'q' or option=='Q':
        print("Exiting")
        break
    else:
        get_user(option)