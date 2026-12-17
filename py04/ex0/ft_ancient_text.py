import sys
import typing


def read_file(name: str) -> str | None:
    print(f"Accessing file '{name}'")
    try:
        file: typing.IO[str] = open(name)
    except OSError as error:
        print(f"Error opening file '{name}': {error}")
        return None
    try:
        content = file.read()
    finally:
        file.close()
    print("---")
    print(content, end="")
    print("---")
    print(f"File '{name}' closed.")
    return content


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery ===")
    read_file(sys.argv[1])


if __name__ == "__main__":
    main()
