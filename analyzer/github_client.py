import requests
import os
from dotenv import load_dotenv
load_dotenv()
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

class GitHubClient:
    def __init__(self,repo_name):
        self.repo_name = repo_name
        self.base_url = f"https://api.github.com/repos/{repo_name}"
        self.header = {
            "Authorization" : f"token {GITHUB_TOKEN}"
        }

    def get_repo_info(self):
        url = self.base_url
        response = requests.get(url, headers=self.header)

        if response.status_code != 200:
            print("Error:", response.json())
            exit()

        return response.json()
    
    def get_pull_requests(self):
        url = f"{self.base_url}/pulls?state=all&per_page=100"
        prs =[]

        while url:
            response = requests.get(url, headers = self.header)
            data = response.json()
            prs.extend(data)
           # print("TOKEN:", GITHUB_TOKEN)
            # pagination handing
            if "next" in response.links:
                url = response.links["next"]["url"]
            else:
                url = None

        return prs

       # print("TOKEN:", GITHUB_TOKEN)