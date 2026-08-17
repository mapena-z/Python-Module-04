#!/usr/bin/env python3

import sys

if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("Usage: ft_ancient_text.py <file>")
    else:
        print("=== Cyber Archives Recovery ===")
        name = sys.argv[1]
        try:
            print(f"Accessing file '{name}'")
            text = open(name)
            content = text.read()
            print("---")
            print(content)
            print("---")
            text.close()
            print(f"File '{name}' closed.")
        except OSError as error:
            print(f"Error opening file '{name}': {error}")
