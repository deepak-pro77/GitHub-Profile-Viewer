import requests


class GitHubViewer:

    def __init__(self):
        self.base_url = "https://api.github.com/users/"

    def get_profile(self, username):

        url = self.base_url + username

        response = requests.get(url)

        if response.status_code != 200:
            print("❌ user not found")
            return None

        return response.json()

    def display_profile(self, data):

        print("\n" + "=" * 40)
        print("GITHUB PROFILE VIEWER")

        print(f"Name : {data['name']}")
        print(f"Username : {data['login']}")
        print(f"Bio : {data['bio']}")
        print(f"Followers : {data['followers']}")
        print(f"Following : {data['following']}")
        print(f"Public Repos : {data['public_repos']}")
        print(f"Location : {data['location']}")
        print(f"Profile URL : {data['html_url']}")
        print("=" * 40)

    def start_app(self):

        print("GitHub Viewer")
        print("-" * 30)

        username = input("Enter Github Username: ")

        data = self.get_profile(username)

        if data:
            self.display_profile(data)


if __name__ == "__main__":
    app = GitHubViewer()
    app.start_app()
