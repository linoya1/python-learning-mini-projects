"""
Israeli ID Generator
Author: Linoy Biton

This program validates Israeli ID numbers and generates the next valid IDs
using either an iterator or a generator.
"""


def check_id_valid(id_number: int) -> bool:
    """
    Validate Israeli ID number using the official checksum algorithm.
    """
    id_str = str(id_number).zfill(9)

    total = 0
    for i, digit in enumerate(id_str):
        num = int(digit)

        if i % 2 == 1:
            num *= 2
            if num > 9:
                num = num // 10 + num % 10

        total += num

    return total % 10 == 0


class IDIterator:
    """
    Iterator that returns valid Israeli ID numbers.
    """

    def __init__(self, start_id: int):
        if start_id < 100000000 or start_id > 999999999:
            raise ValueError("ID must be between 100000000 and 999999999")

        self.current = start_id + 1

    def __iter__(self):
        return self

    def __next__(self):
        while self.current <= 999999999:
            if check_id_valid(self.current):
                valid_id = self.current
                self.current += 1
                return valid_id
            self.current += 1

        raise StopIteration


def id_generator(start_id: int):
    """
    Generator that yields valid Israeli ID numbers.
    """
    current = start_id + 1

    while current <= 999999999:
        if check_id_valid(current):
            yield current
        current += 1


def main():
    id_input = input("Enter ID: ").strip()

    if not id_input.isdigit() or len(id_input) != 9:
        print("Invalid ID format.")
        return

    start_id = int(id_input)

    choice = input("Generator or Iterator? (gen/it): ").strip().lower()

    if choice == "it":
        iterator = IDIterator(start_id)

        for _ in range(10):
            try:
                print(next(iterator))
            except StopIteration:
                break

    elif choice == "gen":
        generator = id_generator(start_id)

        for _ in range(10):
            try:
                print(next(generator))
            except StopIteration:
                break

    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()