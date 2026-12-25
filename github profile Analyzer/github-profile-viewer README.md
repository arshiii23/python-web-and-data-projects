# GitHub Profile Viewer

A Python script that uses the GitHub API to show basic details about a user's public profile.

## Features
- Accepts a GitHub username
- Shows the name, number of public repositories and follower count
- Prints a message if the request is unsuccessful

## Technologies
Python, Requests, GitHub REST API

## How to Run
Open a terminal in this project folder, then run:

```bash
pip install requests
python main.py
```

## Limitations
- Any failed request shows "User not found", including rate limits
- Shows "None" if the user hasn't set a name
- Does not handle network errors

## Future Improvements
- Better error messages
- Show popular repositories and languages used

## Author
**Arsheen Shaikh**
