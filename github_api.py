import requests

def get_user_profile(username):
    """
    Fetch GitHub user profile information.
    """

    url = f"https://api.github.com/users/{username}"

    response = requests.get(url)

    if response.status_code == 200:
        return response.json()

    return None
def get_user_repositories(username):
    """
    Fetch all public repositories of a user.
    """

    url = f"https://api.github.com/users/{username}/repos"

    response = requests.get(url)

    if response.status_code == 200:
        return response.json()

    return None
if __name__ == "__main__":

    repos = get_user_repositories("torvalds")

    print("Total Repositories:", len(repos))

    for repo in repos[:3]:
        print(repo["name"])