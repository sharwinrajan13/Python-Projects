def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        1 / 0
    elif operation_number == 2:
        open("/non/existent/file")
    elif operation_number == 3:
        # mypy reports this line on purpose: it must raise TypeError
        "plants: " + 5


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    for number in range(5):
        print(f"Testing operation {number}...")
        try:
            garden_operations(number)
            print("Operation completed successfully")
        except ValueError as error:
            print(f"Caught ValueError: {error}")
        except ZeroDivisionError as error:
            print(f"Caught ZeroDivisionError: {error}")
        except FileNotFoundError as error:
            print(f"Caught FileNotFoundError: {error}")
        except TypeError as error:
            print(f"Caught TypeError: {error}")

    print("\nTesting multiple error types in one except...")
    for number in range(4):
        try:
            garden_operations(number)
        except (ValueError, ZeroDivisionError,
                FileNotFoundError, TypeError) as error:
            print(f"Caught an error: {error}")

    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
