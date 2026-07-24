import random

word_list = ["python", "hangman", "computer", "college", "keyboard"]

chosen_word = random.choice(word_list)

guessed_letters = []
for letter in chosen_word:
    guessed_letters.append("_")

max_wrong_guesses = 6
wrong_guesses = 0

letters_used = []

print("Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print("You have", max_wrong_guesses, "wrong guesses allowed.")

game_over = False

while not game_over:
    print("\nWord: " + " ".join(guessed_letters))
    print("Wrong guesses left:", max_wrong_guesses - wrong_guesses)
    print("Letters already tried:", letters_used)

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    if guess in letters_used:
        print("You already guessed that letter. Try a different one.")
        continue

    letters_used.append(guess)

    if guess in chosen_word:
        print("Good guess!", guess, "is in the word.")
        index = 0
        while index < len(chosen_word):
            if chosen_word[index] == guess:
                guessed_letters[index] = guess
            index = index + 1
    else:
        wrong_guesses = wrong_guesses + 1
        print("Wrong guess!", guess, "is not in the word.")

    if "_" not in guessed_letters:
        print("\nCongratulations! You guessed the word:", chosen_word)
        game_over = True

    elif wrong_guesses == max_wrong_guesses:
        print("\nGame Over! You ran out of guesses.")
        print("The word was:", chosen_word)
        game_over = True

print("\nThanks for playing Hangman!")
