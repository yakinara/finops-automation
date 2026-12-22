# Learning Log

## Day 1
- Checked tools on Oracle Linux 10.2: Python 3.12 present, git and pip missing.
- Installed git and pip with dnf
- Created a virtual environment (.venv) to isolate project packages
- Installed boto3 and saved dependencies to requirements.txt
- Learned: a venv only stays active in the terminal where I activated it.

## Day 2
- Created a public GitHub repo and an SSH key pair for the VM.
- Hit "Key is invalid" when pasting the public key. Cause: line breaks from terminal wrapping.
- First commit and push to GitHub.
- Learned: the push URL must be the SSH form (git@github.com:...), not HTTPS.

## Day 3
- Installed moto[server] and started a local mock AWS server on port 5000
- Pointed boto3 at the mock with endpoint_url and dummy credentials.
- Created anf listed an S3 bucket against the mock
- Learned: "Pipe to stdout was broken" from head is harmless, and the command is moto_server (underscore).
