#!/usr/bin/env python3

import sys

if __name__ == "__main__":
    if len(sys.argv) == 1:
        sys.stderr.write("[STDERR] Usage: ft_stream_management.py <file>\n")
    else:
        print("=== Cyber Archives Recovery & Preservation ===")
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
            print("")
            print("Transform data:")
            print("---")
            lines = content.split("\n")
            content_modified = []
            for line in lines:
                if line != "":
                    content_modified.append(line + "#")
            new_content = "\n".join(content_modified)
            print(new_content)
            print("---")
            print("Enter new file name (or empty): ", end="")
            sys.stdout.flush()
            user_input = sys.stdin.readline().strip()
            if len(user_input) == 0:
                print("Not saving data.")
            else:
                try:
                    new_text = open(user_input, "w")
                    print(f"Saving data to '{user_input}'")
                    new_text.write(new_content)
                    print(f"Data saved in file '{user_input}'.")
                    new_text.close()
                except OSError as error:
                    sys.stderr.write(f"[STDERR] Error opening file "
                                     f"'{user_input}': {error}\n")
                    sys.stderr.write("Data not saved.\n")
        except OSError as error:
            sys.stderr.write(f"[STDERR] Error opening file "
                             f"'{name}': {error}\n")
