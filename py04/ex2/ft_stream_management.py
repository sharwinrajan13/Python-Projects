import sys
import typing


def error(message: str) -> None:
    sys.stderr.write(f"[STDERR] {message}\n")
    sys.stderr.flush()


def read_file(name: str) -> str | None:
    print(f"Accessing file '{name}'")
    try:
        file: typing.IO[str] = open(name)
    except OSError as err:
        error(f"Error opening file '{name}': {err}")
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


def transform(content: str) -> str:
    result = ""
    for line in content.splitlines():
        result += line + "#\n"
    return result


def save_file(name: str, content: str) -> None:
    print(f"Saving data to '{name}'")
    try:
        file: typing.IO[str] = open(name, "w")
    except OSError as err:
        error(f"Error opening file '{name}': {err}")
        print("Data not saved.")
        return
    try:
        file.write(content)
    finally:
        file.close()
    print(f"Data saved in file '{name}'.")


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    content = read_file(sys.argv[1])
    if content is None:
        return
    new_content = transform(content)
    print("Transform data:")
    print("---")
    print(new_content, end="")
    print("---")
    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    name = sys.stdin.readline().strip()
    if name == "":
        print("Not saving data.")
    else:
        save_file(name, new_content)


if __name__ == "__main__":
    main()
