#!/usr/bin/env python3

def secure_archive(file_name: str, file_mode: str = "read",
                   file_contain: str = "") -> tuple[bool, str]:

    if file_mode == "write":
        try:
            with open(file_name, "w") as text:
                text.write(file_contain)
                return (True, "Content successfully written to file")
        except OSError as error:
            return (False, str(error))
    else:
        try:
            with open(file_name) as text:
                content = text.read()
                return (True, str(content))
        except OSError as error:
            return (False, str(error))


if __name__ == "__main__":
    print("=== Cyber Archives Security ===")
    print()
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))
    print()
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd"))
    print()
    print("Using 'secure_archive' to read from a regular file:")
    print(secure_archive("ancient_fragment.txt"))
    print()
    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("ancient_fragment.txt", "write", "example"))
