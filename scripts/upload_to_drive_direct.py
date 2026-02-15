#!/usr/bin/env python3
"""
Upload Charli's files to Google Drive using direct Google API
"""

import os
import json
import base64
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from googleapiclient.errors import HttpError

# If modifying these scopes, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/drive.file']

# Paths
CREDENTIALS_FILE = '/home/alan/.openclaw/workspace/credentials/google_drive.json'
TOKEN_FILE = '/home/alan/.openclaw/workspace/credentials/token_drive.json'

def get_credentials():
    """Load or create OAuth credentials."""
    creds = None
    
    # Load existing token
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    
    # If no valid credentials, authenticate
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists(CREDENTIALS_FILE):
                print("❌ Credentials file not found!")
                print(f"   Expected: {CREDENTIALS_FILE}")
                return None
            
            # Load client config from credentials file
            with open(CREDENTIALS_FILE, 'r') as f:
                client_config = json.load(f)
            
            flow = InstalledAppFlow.from_client_config(client_config, SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Save credentials for next run
        os.makedirs(os.path.dirname(TOKEN_FILE), exist_ok=True)
        with open(TOKEN_FILE, 'w') as f:
            f.write(creds.to_json())
    
    return creds

def create_folder(service, name, parent_id=None):
    """Create a folder in Google Drive."""
    file_metadata = {
        'name': name,
        'mimeType': 'application/vnd.google-apps.folder'
    }
    if parent_id:
        file_metadata['parents'] = [parent_id]
    
    try:
        file = service.files().create(body=file_metadata, fields='id').execute()
        print(f"📁 Folder created: {name} (ID: {file.get('id')})")
        return file.get('id')
    except HttpError as error:
        print(f"❌ Error creating folder: {error}")
        return None

def upload_file(service, local_path, folder_id=None):
    """Upload a file to Google Drive."""
    filename = os.path.basename(local_path)
    
    file_metadata = {
        'name': filename,
    }
    if folder_id:
        file_metadata['parents'] = [folder_id]
    
    # Read file content
    with open(local_path, 'rb') as f:
        content = f.read()
    
    media = MediaFileUpload(local_path, resumable=True)
    
    try:
        file = service.files().create(body=file_metadata, media_body=media, fields='id,name,webViewLink').execute()
        print(f"📤 Uploaded: {filename} (ID: {file.get('id')})")
        return file
    except HttpError as error:
        print(f"❌ Error uploading {filename}: {error}")
        return None

def main():
    print("🚀 Uploading Charli's files to Google Drive (Direct API)")
    print("=" * 60)
    
    # Get credentials
    creds = get_credentials()
    if not creds:
        print("\n❌ No credentials. Please run google_drive_auth.py first to authenticate.")
        return
    
    # Build service
    service = build('drive', 'v3', credentials=creds)
    
    # Create Charli folder
    print("\n📁 Creating 'Charli' folder...")
    folder_id = create_folder(service, 'Charli')
    if not folder_id:
        print("❌ Failed to create folder, using root directory")
        folder_id = None
    
    # Files to upload
    FILES_TO_UPLOAD = [
        # Core Charli files
        '/home/alan/.openclaw/workspace/SOUL.md',
        '/home/alan/.openclaw/workspace/IDENTITY.md',
        '/home/alan/.openclaw/workspace/MEMORY.md',
        '/home/alan/.openclaw/workspace/USER.md',
        '/home/alan/.openclaw/workspace/TOOLS.md',
        '/home/alan/.openclaw/workspace/AGENTS.md',
        '/home/alan/.openclaw/workspace/HEARTBEAT.md',
        
        # Scripts
        '/home/alan/.openclaw/workspace/scripts/memory_snapshot.py',
        '/home/alan/.openclaw/workspace/scripts/daily_backup.py',
        '/home/alan/.openclaw/workspace/scripts/google_drive_auth.py',
        '/home/alan/.openclaw/workspace/scripts/compress_context.py',
        '/home/alan/.openclaw/workspace/scripts/upload_to_drive.py',
        
        # Skills
        '/home/alan/.openclaw/workspace/skills/composio/SKILL.md',
        '/home/alan/.openclaw/workspace/skills/composio/composio_tools.py',
        
        # OpenClaw related
        '/home/alan/.openclaw/workspace/openclaw_local.py',
        '/home/alan/.openclaw/workspace/fix_openclaw_scheduler.py',
    ]
    
    # Add memory files
    MEMORY_DIR = '/home/alan/.openclaw/workspace/memory/'
    for f in sorted(os.listdir(MEMORY_DIR)):
        if f.endswith('.md'):
            FILES_TO_UPLOAD.append(os.path.join(MEMORY_DIR, f))
    
    print(f"\n📂 Uploading {len(FILES_TO_UPLOAD)} files...")
    print("=" * 60)
    
    uploaded = 0
    failed = 0
    
    for filepath in FILES_TO_UPLOAD:
        if os.path.exists(filepath):
            result = upload_file(service, filepath, folder_id)
            if result:
                uploaded += 1
            else:
                failed += 1
        else:
            print(f"⚠️  Not found: {filepath}")
            failed += 1
    
    print("\n" + "=" * 60)
    print(f"✅ Uploaded: {uploaded}")
    print(f"❌ Failed: {failed}")
    print(f"📁 Total: {len(FILES_TO_UPLOAD)}")

if __name__ == '__main__':
    main()
