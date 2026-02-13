#!/usr/bin/env python3
import sys
import os
import requests
import json
import argparse

# Check for API token
TOKEN = os.environ.get("HACKMD_API_TOKEN")
BASE_URL = "https://api.hackmd.io/v1"

def get_headers():
    if not TOKEN:
        print("Error: HACKMD_API_TOKEN environment variable is not set.", file=sys.stderr)
        sys.exit(1)
    return {
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json"
    }

def get_me():
    response = requests.get(f"{BASE_URL}/me", headers=get_headers())
    if response.status_code == 200:
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"Error: {response.status_code} - {response.text}", file=sys.stderr)

def list_notes(limit=5):
    response = requests.get(f"{BASE_URL}/history?limit={limit}", headers=get_headers())
    if response.status_code == 200:
        notes = response.json()
        print(json.dumps(notes, indent=2))
    else:
        print(f"Error: {response.status_code} - {response.text}", file=sys.stderr)

def get_note(note_id):
    response = requests.get(f"{BASE_URL}/notes/{note_id}", headers=get_headers())
    if response.status_code == 200:
        print(response.json().get("content", ""))
    else:
        print(f"Error: {response.status_code} - {response.text}", file=sys.stderr)

def create_note(title, content, tags=None):
    payload = {
        "title": title,
        "content": content,
        "readPermission": "owner",
        "writePermission": "owner",
        "commentPermission": "owners"
    }
    if tags:
        payload["tags"] = tags

    response = requests.post(f"{BASE_URL}/notes", headers=get_headers(), json=payload)
    if response.status_code == 200 or response.status_code == 201:
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"Error: {response.status_code} - {response.text}", file=sys.stderr)

def update_note(note_id, content=None, tags=None):
    payload = {}
    if content:
        payload["content"] = content
    if tags:
        payload["tags"] = tags
        
    if not payload:
        print("Error: Nothing to update.", file=sys.stderr)
        return

    response = requests.patch(f"{BASE_URL}/notes/{note_id}", headers=get_headers(), json=payload)
    if response.status_code == 200 or response.status_code == 202:
        print(f"Note {note_id} updated successfully.")
    else:
        print(f"Error: {response.status_code} - {response.text}", file=sys.stderr)

def main():
    parser = argparse.ArgumentParser(description="HackMD CLI Tool")
    subparsers = parser.add_subparsers(dest="command", help="Command to execute")

    # Me command
    subparsers.add_parser("me", help="Get current user profile")

    # List notes
    list_parser = subparsers.add_parser("list", help="List recent notes")
    list_parser.add_argument("--limit", type=int, default=5, help="Number of notes to list")

    # Get note
    get_parser = subparsers.add_parser("read", help="Read a note content")
    get_parser.add_argument("id", help="Note ID")

    # Create note
    create_parser = subparsers.add_parser("create", help="Create a new note")
    create_parser.add_argument("--title", required=True, help="Note title")
    create_parser.add_argument("--content", required=True, help="Note content (markdown)")
    create_parser.add_argument("--tags", help="Comma-separated tags (e.g. tag1,tag2)")

    # Update note
    update_parser = subparsers.add_parser("update", help="Update a note content")
    update_parser.add_argument("id", help="Note ID")
    update_parser.add_argument("--content", help="New note content (markdown)")
    update_parser.add_argument("--tags", help="Comma-separated tags (e.g. tag1,tag2)")

    args = parser.parse_args()

    if args.command == "me":
        get_me()
    elif args.command == "list":
        list_notes(args.limit)
    elif args.command == "read":
        get_note(args.id)
    elif args.command == "create":
        tags_list = args.tags.split(",") if args.tags else []
        create_note(args.title, args.content, tags_list)
    elif args.command == "update":
        tags_list = args.tags.split(",") if args.tags else None
        update_note(args.id, args.content, tags_list)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
