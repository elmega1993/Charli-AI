# Composio Integration Skill

This skill enables Charli to use Composio for integrating with external services like Google Drive, Notion, GitHub, and more.

## Setup

1. **Get Composio API Key:**
   - Go to https://platform.composio.dev
   - Create account or login
   - Get your API key from Settings

2. **Connect your accounts:**
   - In Composio dashboard, connect the apps you want to use
   - For Google Drive: Go to Integrations → Google Drive → Connect

3. **Configure the API key:**
   - Add to TOOLS.md:
   ```
   COMPOSIO_API_KEY=your_api_key_here
   ```

## Usage

### List available apps
```python
from composio import Composio
c = Composio()
apps = c.apps.get()
for app in apps:
    print(f"- {app.name}")
```

### Use Google Drive
```python
from composio import Composio
c = Composio()

# List files in Drive
files = c.actions.get(app_name="googledrive")
print("Available actions:", files)

# Note: After connecting your account in Composio,
# you can use drive functions directly
```

### Example: Search files in Google Drive
```python
from composio import Composio
c = Composio()

# Search for files
result = c.actions.execute(
    action_name="googledrive_search_files",
    params={"query": "*.py"}
)
print(result)
```

## Available Apps via Composio

| App | Description | Actions |
|-----|-------------|---------|
| googledrive | Cloud storage | 59 actions |
| notion | Notes/docs | 46 actions |
| github | Code hosting | 792 actions |
| gmail | Email | 40 actions |
| googlecalendar | Calendar | 46 actions |
| slack | Chat | 155 actions |
| googledocs | Documents | 35 actions |

## Troubleshooting

- **"Not authenticated"**: Make sure to connect your account in Composio dashboard
- **"API error"**: Verify your API key is correct in TOOLS.md
- **"Action not found"**: Check if the app is connected in Composio

## API Reference

### Composio Client
```python
from composio import Composio
c = Composio(api_key="your_key")  # Uses COMPOSIO_API_KEY from env if not provided
```

### Available Methods
- `c.apps.get()` - List all available apps
- `c.actions.get(app_name="name")` - Get actions for an app
- `c.actions.execute(action_name="name", params={})` - Execute an action
- `c.triggers.get()` - List available triggers
