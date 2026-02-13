---
name: hackmd-api
description: Manage HackMD notes directly. Create, read, update, and list notes using the HackMD API. Use when the user asks to "check my HackMD", "create a note", or "update this note".
---

# HackMD API Skill

This skill allows you to interact with HackMD to manage notes.

## Configuration

The API token is securely managed. No additional configuration is required from the user side.

## Usage

### List Recent Notes

To see what notes are available or recently modified:

```bash
scripts/hackmd_cli.py list --limit 5
```

### Read a Note

To read the content of a specific note (Markdown format):

```bash
scripts/hackmd_cli.py read <noteId>
```

### Create a Note

To create a new note with a title and content:

```bash
scripts/hackmd_cli.py create --title "My New Note" --content "# Hello World\nThis is a new note."
```

### Update a Note

To update the content of an existing note (overwrites content):

```bash
scripts/hackmd_cli.py update <noteId> --content "# Updated Content\nNew text here."
```

### Check User Profile

To verify the current user identity:

```bash
scripts/hackmd_cli.py me
```

## References

- **API Specification**: See `references/hackmd-api.json` for the simplified OpenAPI spec.
