import random


def choose_word(file_path, index):
    """
    Selects a word from a file based on index.
    """
    try:
        with open(file_path, "r") as file:
            words = file.read().split()

        unique_words = list(dict.fromkeys(words))
        chosen_word = words[index % len(words)]

        return len(unique_words), chosen_word

    except FileNotFoundError:
        print("Word file not found.")
        return None, None


def display_word(secret_word, guessed_letters):
    display = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print(display.strip())


def main():
    file_path = input("Enter word file path: ")
    index = int(input("Enter index: "))

    num_unique_words, secret_word = choose_word(file_path, index)

    if secret_word is None:
        return

    guessed_letters = []
    wrong_guesses = 0
    max_attempts = 6

    print("Let's start!")

    while wrong_guesses < max_attempts:
        display_word(secret_word, guessed_letters)

        guess = input("Guess a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("Invalid input.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess not in secret_word:
            wrong_guesses += 1
            print("Wrong guess.")

        if all(letter in guessed_letters for letter in secret_word):
            print("WIN")
            return

    print("LOSE")
    print("The word was:", secret_word)


if __name__ == "__main__":
    main()