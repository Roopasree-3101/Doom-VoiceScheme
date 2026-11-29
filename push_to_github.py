"""
VoiceScheme - Automated GitHub Repository Sync Script
Uploads and synchronizes all project files directly to https://github.com/Roopasree-3101/Doom-VoiceScheme
"""

import os
import base64
import urllib.request
import json

REPO_OWNER = "Roopasree-3101"
REPO_NAME = "Doom-VoiceScheme"
BRANCH = "main"

# Get GitHub Token from user input or environment variable
token = os.environ.get("GITHUB_TOKEN")
if not token:
    print("=" * 60)
    print("🚀 VoiceScheme GitHub Auto-Sync Tool")
    print("=" * 60)
    print(f"Target Repository: https://github.com/{REPO_OWNER}/{REPO_NAME}")
    print("\nTo push files, generate a quick GitHub Personal Access Token:")
    print("1. Go to: https://github.com/settings/tokens (Tokens classic)")
    print("2. Click 'Generate new token' -> check 'repo' permission")
    print("3. Copy the token and paste it below.\n")
    token = input("Enter your GitHub Personal Access Token (ghp_...): ").strip()

if not token:
    print("❌ No token provided. Aborting.")
    exit(1)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FILES_TO_UPLOAD = [
    "app.py",
    "requirements.txt",
    "Dockerfile",
    "docker-compose.yml",
    ".gitignore",
    "README.md",
    "pitch_deck_content.md",
    "demo_video_script.md",
    "data/schemes.json",
    "templates/index.html",
    "static/css/style.css",
    "static/js/app.js",
    # Core Services
    "core/__init__.py",
    "core/language_detector.py",
    "core/nlp_engine.py",
    "core/matching_engine.py",
    "core/tts_service.py",
    # Routes / Blueprints
    "routes/__init__.py",
    "routes/api.py",
    "routes/web.py",
    # Test Suite
    "tests/__init__.py",
    "tests/test_core.py",
    "tests/test_api.py"
]

def get_file_sha(file_path):
    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/contents/{file_path}?ref={BRANCH}"
    req = urllib.request.Request(url, headers={
        "Authorization": f"token {token}",
        "User-Agent": "VoiceScheme-Uploader"
    })
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode())
            return data.get("sha")
    except Exception:
        return None

def upload_file(rel_path):
    full_path = os.path.join(BASE_DIR, rel_path.replace("/", os.sep))
    if not os.path.exists(full_path):
        print(f"⚠️ Skipping {rel_path} (file not found locally)")
        return False

    with open(full_path, "rb") as f:
        content_bytes = f.read()
    content_b64 = base64.b64encode(content_bytes).decode("utf-8")

    sha = get_file_sha(rel_path)
    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/contents/{rel_path}"
    
    payload = {
        "message": f"Add {rel_path} for Scaler Hackathon Round 2 Prototype",
        "content": content_b64,
        "branch": BRANCH
    }
    if sha:
        payload["sha"] = sha

    data_json = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data_json, headers={
        "Authorization": f"token {token}",
        "Content-Type": "application/json",
        "User-Agent": "VoiceScheme-Uploader"
    }, method="PUT")

    try:
        with urllib.request.urlopen(req) as resp:
            if resp.status in (200, 201):
                print(f"✅ Synced: {rel_path}")
                return True
    except urllib.error.HTTPError as e:
        print(f"❌ Failed {rel_path}: HTTP {e.code} - {e.read().decode()[:100]}")
        return False
    except Exception as e:
        print(f"❌ Failed {rel_path}: {e}")
        return False

print(f"\nStarting sync to https://github.com/{REPO_OWNER}/{REPO_NAME} (branch: {BRANCH})...\n")
success_count = 0
for f in FILES_TO_UPLOAD:
    if upload_file(f):
        success_count += 1

print(f"\n🎉 Successfully synced {success_count}/{len(FILES_TO_UPLOAD)} files to GitHub!")
print(f"Check your repository at: https://github.com/{REPO_OWNER}/{REPO_NAME}")
