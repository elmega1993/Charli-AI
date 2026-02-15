#!/usr/bin/env python3
"""
Composio Tools for Charli
Provides access to Google Drive, Notion, GitHub, and other apps via Composio.
"""

import os
from composio import Composio

# Load API key from TOOLS.md or environment
def get_composio_client():
    """Initialize Composio client with API key."""
    api_key = os.environ.get("COMPOSIO_API_KEY")
    if not api_key:
        # Try to read from TOOLS.md (simple parsing)
        try:
            with open("/home/alan/.openclaw/workspace/TOOLS.md", "r") as f:
                content = f.read()
                for line in content.split("\n"):
                    if "COMPOSIO_API_KEY=" in line:
                        api_key = line.split("=")[1].strip()
                        break
        except:
            pass
    
    if not api_key:
        raise ValueError("COMPOSIO_API_KEY not found. Add it to TOOLS.md or set environment variable.")
    
    return Composio(api_key=api_key)


def list_apps():
    """List all available apps in Composio."""
    c = get_composio_client()
    apps = c.apps.get()
    return [app.name for app in apps]


def list_drive_files(query=None, folder_id=None, max_results=20):
    """
    List files in Google Drive.
    
    Args:
        query: Search query (e.g., "name contains 'test'")
        folder_id: Specific folder ID to search in
        max_results: Maximum number of files to return
    """
    c = get_composio_client()
    
    # Note: Actual implementation depends on Composio's Drive actions
    # This is a placeholder for the actual action call
    print("📁 Google Drive Files")
    print("=" * 40)
    print(f"Query: {query or 'All files'}")
    print(f"Max results: {max_results}")
    print("\n(Note: Connect Google Drive in Composio dashboard first)")
    
    return {"status": "pending_connection"}


def create_drive_folder(name, parent_id=None):
    """Create a folder in Google Drive."""
    c = get_composio_client()
    
    print(f"📁 Creating folder: {name}")
    if parent_id:
        print(f"   Parent: {parent_id}")
    
    # Placeholder for actual action
    return {"status": "pending_connection"}


def upload_to_drive(local_path, folder_id=None, name=None):
    """
    Upload a file to Google Drive.
    
    Args:
        local_path: Path to local file
        folder_id: Target folder ID (optional)
        name: Name for the file in Drive (optional, uses filename if not provided)
    """
    c = get_composio_client()
    
    import os
    filename = name or os.path.basename(local_path)
    
    print(f"📤 Uploading to Drive: {filename}")
    print(f"   From: {local_path}")
    
    if folder_id:
        print(f"   To folder: {folder_id}")
    
    # Placeholder for actual action
    return {"status": "pending_connection"}


def download_from_drive(file_id, local_path):
    """Download a file from Google Drive."""
    c = get_composio_client()
    
    print(f"📥 Downloading from Drive: {file_id}")
    print(f"   To: {local_path}")
    
    # Placeholder for actual action
    return {"status": "pending_connection"}


def search_notion(query):
    """Search for pages in Notion."""
    c = get_composio_client()
    
    print(f"🔍 Searching Notion: {query}")
    
    # Placeholder
    return {"status": "pending_connection"}


def create_notion_page(title, content, parent_id=None):
    """Create a new page in Notion."""
    c = get_composio_client()
    
    print(f"📓 Creating Notion page: {title}")
    
    # Placeholder
    return {"status": "pending_connection"}


def github_create_issue(repo, title, body=None):
    """Create an issue on GitHub."""
    c = get_composio_client()
    
    print(f"🐙 Creating GitHub issue in {repo}")
    print(f"   Title: {title}")
    
    # Placeholder
    return {"status": "pending_connection"}


if __name__ == "__main__":
    print("🛠 Composio Tools for Charli")
    print("=" * 50)
    
    try:
        c = get_composio_client()
        apps = list_apps()
        print(f"\n✅ Connected! Available apps ({len(apps)}):")
        for app in sorted(apps):
            print(f"  - {app}")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nTo fix:")
        print("1. Get API key from https://platform.composio.dev")
        print("2. Add COMPOSIO_API_KEY to TOOLS.md")
        print("3. Connect your accounts in Composio dashboard")
