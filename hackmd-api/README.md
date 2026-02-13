# HackMD API Skill

A lightweight OpenClaw skill to manage HackMD notes directly from the agent. This skill wraps the HackMD API to provide essential note management capabilities like creating, reading, updating, and listing notes.

## Features

- **Profile Check**: Verify current user identity (`/me`).
- **List Notes**: Retrieve recent note history (`/history`).
- **Read Note**: Fetch note content (`/notes/{id}`).
- **Create Note**: Create new notes with title, content, and tags (`/notes`).
- **Update Note**: Modify existing note content and tags (`/notes/{id}`).

## Directory Structure

```text
hackmd-api/
├── SKILL.md                 # Entry point for OpenClaw (instructions)
├── README.md                # This file (human-readable docs)
├── references/
│   └── hackmd-api.json      # Simplified OpenAPI spec for the agent
└── scripts/
    ├── hackmd_cli.py        # Main CLI tool interacting with the API
    └── filter_spec.py       # Utility to minify the full Swagger spec
```

## Setup & Security

This skill requires a HackMD API Access Token.

**DO NOT** hardcode the token in the scripts. Instead, configure it safely in OpenClaw:

1.  **Get a Token**: Visit [HackMD API Authorization](https://hackmd.io/@hackmd-api/api-authorization).
2.  **Configure OpenClaw**:
    ```bash
    openclaw config set skills.entries.hackmd-api.env.HACKMD_API_TOKEN <YOUR_TOKEN>
    ```
3.  **Restart Gateway**:
    ```bash
    openclaw gateway restart
    ```

## Usage (Manual)

While the agent uses this skill automatically, you can also run the script manually for testing:

```bash
# Set token temporarily for manual run
export HACKMD_API_TOKEN="<YOUR_TOKEN>"

# Check identity
./scripts/hackmd_cli.py me

# List recent notes
./scripts/hackmd_cli.py list --limit 3

# Create a note
./scripts/hackmd_cli.py create --title "Test Note" --content "# Test" --tags "test,demo"
```

## Development

If you need to update the API reference:
1. Download the full `swagger.json` from HackMD.
2. Modify `scripts/filter_spec.py` to include new desired endpoints.
3. Run `python3 scripts/filter_spec.py` to regenerate `references/hackmd-api.json`.
