
#pip install PyGithub



from github import Github
import base64

# Your GitHub personal access token (PAT)
TOKEN = "your_personal_access_token"  
REPO_NAME = "username/repo"  # e.g. ArpitYadav/my-azure-function
FILE_PATH = "test.py"        # path in repo
LOCAL_FILE = "local_test.py" # local file to upload/update
COMMIT_MESSAGE = "Added test.py via Python script"

# Authenticate
g = Github(TOKEN)
repo = g.get_repo(REPO_NAME)

# Read local file content
with open(LOCAL_FILE, "rb") as f:
    content = f.read()

try:
    # Check if file exists
    contents = repo.get_contents(FILE_PATH)
    # Update existing file
    repo.update_file(contents.path, COMMIT_MESSAGE, content, contents.sha)
    print("File updated!")
except:
    # Create new file if it doesn't exist
    repo.create_file(FILE_PATH, COMMIT_MESSAGE, content)
    print("File created!")
