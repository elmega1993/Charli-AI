#!/usr/bin/env python3
"""
Upload Charli's files to Google Drive via Composio
"""

import os
import base64
from composio import Composio

# Initialize Composio
c = Composio(api_key='ak_ca_kkq71fx0lWJs7anZQ')

# Connector ID for Google Drive
CONNECTOR_ID = '21317464-f0db-4aa0-a4ec-fd2cc934d4c9'

# Files to upload (relevant ones only)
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
    
    # Skills
    '/home/alan/.openclaw/workspace/skills/composio/SKILL.md',
    '/home/alan/.openclaw/workspace/skills/composio/composio_tools.py',
    
    # OpenClaw related
    '/home/alan/.openclaw/workspace/openclaw_local.py',
    '/home/alan/.openclaw/workspace/fix_openclaw_scheduler.py',
]

# Memory files
MEMORY_DIR = '/home/alan/.openclaw/workspace/memory/'
for f in os.listdir(MEMORY_DIR):
    if f.endswith('.md'):
        FILES_TO_UPLOAD.append(os.path.join(MEMORY_DIR, f))

def upload_file(local_path, folder_id=None):
    """Upload a file to Google Drive."""
    filename = os.path.basename(local_path)
    
    # Read file content
    with open(local_path, 'rb') as f:
        content = f.read()
    
    # Encode to base64
    content_b64 = base64.b64encode(content).decode('utf-8')
    
    # Create file metadata
    name = os.path.basename(local_path)
    
    print(f"📤 Uploading: {name}")
    
    try:
        result = c.actions.execute(
            action='GOOGLEDRIVE_CREATE_FILE',
            params={
                'name': name,
                'mimeType': 'application/octet-stream',
                'content': content_b64,
            },
            connected_account=CONNECTOR_ID
        )
        print(f"   ✅ Uploaded")
        return result
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return None

def create_folder(name, parent_id=None):
    """Create a folder in Google Drive."""
    print(f"📁 Creating folder: {name}")
    
    try:
        result = c.actions.execute(
            action='GOOGLEDRIVE_CREATE_FOLDER',
            params={
                'name': name,
            },
            connected_account=CONNECTOR_ID
        )
        print(f"   ✅ Folder created")
        return result
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return None

def main():
    print("🚀 Uploading Charli's files to Google Drive")
    print("=" * 60)
    
    # Create Charli folder
    folder = create_folder('Charli')
    
    print(f"\n📂 Uploading {len(FILES_TO_UPLOAD)} files...")
    print("=" * 60)
    
    uploaded = 0
    failed = 0
    
    for filepath in FILES_TO_UPLOAD:
        if os.path.exists(filepath):
            result = upload_file(filepath)
            if result:
                uploaded += 1
            else:
                failed += 1
        else:
            print(f"⚠️  File not found: {filepath}")
            failed += 1
    
    print("\n" + "=" * 60)
    print(f"✅ Uploaded: {uploaded}")
    print(f"❌ Failed: {failed}")
    print(f"📁 Total: {len(FILES_TO_UPLOAD)}")

if __name__ == "__main__":
    main()
