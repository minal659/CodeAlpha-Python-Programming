import random

def play_hangman():
    words = ["apple", "mango", "grape", "peach", "melon"]

    secret_word = random.choice(words)
    guessed_letters = []   
    wrong_guesses = 0
    max_wrong = 6

    print("\n Welcome to Hangman!")
    print("Guess the word, one letter at a time.")
    print("_ " * len(secret_word))  

    while wrong_guesses < max_wrong:
        guess = input("Enter a letter: ").lower()

        
        if len(guess) != 1 or not guess.isalpha():
            print(" Please enter a single alphabet letter.")
            continue
        if guess in guessed_letters:
            print(" You already guessed that letter.")
            continue

       
        if guess in secret_word:
            guessed_letters.append(guess)
            print(" Good guess!")
        else:
            wrong_guesses += 1
            print(f" Wrong! You have {max_wrong - wrong_guesses} tries left.")

        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        print(display_word.strip())

        if all(letter in guessed_letters for letter in secret_word):
            print(f"🎉 Congratulations! You guessed the word: {secret_word}")
            break

    if wrong_guesses == max_wrong:
        print(f" Game over! The word was: {secret_word}")


while True:
    play_hangman()
    again = input("\nDo you want to play again? (yes/no): ").lower()
    if again != "yes":
        print(" Thanks for playing! Goodbye.")
        break
