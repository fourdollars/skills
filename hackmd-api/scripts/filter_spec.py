#!/usr/bin/env python3
import json
import sys
import os

# Filter and simplify the OpenAPI spec for HackMD
def filter_hackmd_spec(spec_path, output_path):
    with open(spec_path, 'r') as f:
        spec = json.load(f)

    # Simplified structure
    simplified = {
        "info": spec.get("info", {}),
        "paths": {}
    }

    # Only include the paths we care about
    target_paths = [
        "/me",
        "/notes",
        "/notes/{noteId}",
        "/history"
    ]
    
    for path, methods in spec.get("paths", {}).items():
        if path in target_paths:
            simplified["paths"][path] = methods

    # Write the simplified spec
    with open(output_path, 'w') as f:
        json.dump(simplified, f, indent=2)

if __name__ == "__main__":
    spec_file = "hackmd_swagger.json"
    output_file = "references/hackmd-api.json"
    
    if os.path.exists(spec_file):
        filter_hackmd_spec(spec_file, output_file)
        print(f"Simplified spec written to {output_file}")
    else:
        print(f"Error: {spec_file} not found")
