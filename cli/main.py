
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from analyzer.github_client import GitHubClient

def main():
    if len(sys.argv) < 2:
        print("Usage : python cli/main.py owner/repo")
        return
    
    repo_name = sys.argv[1]

    client = GitHubClient(repo_name)

    print(f"\nFetching data for {repo_name}...\n")

    '''repo_info = client.get_repo_info()
    print(repo_info)
    exit()
    prs = client.get_pull_requests()

    print("Repository:", repo_info["full_name"])
    print("stars:",repo_info["stargazers_count"])
    print("Total PRs fetched:", len(prs))
'''
    repo_info = client.get_repo_info()

# Error handling
    if "full_name" not in repo_info:
        print("Error fetching repo data.")
        print("Full response:", repo_info)
        exit()

    print("Repository:", repo_info["full_name"])
    print("Stars:", repo_info["stargazers_count"])
    print("Forks:", repo_info["forks_count"])


if __name__ == "__main__":
    main()
    


