import random

def get_word():
    # Predefined list of 5 words
    words = ["python", "keyboard", "laptop", "desktop", "program"]
    return random.choice(words)

def display_word(word, guessed_letters):
    # Display the word with underscores for unguessed letters
    # Example: p _ t h _ _
    return " ".join([letter if letter in guessed_letters else "_" for letter in word])

def play_hangman():
    print("=" * 40)
    print("Welcome to Hangman!")
    print("=" * 40)
    
    word = get_word()
    guessed_letters = set()
    incorrect_guesses = 0
    max_incorrect = 6
    
    while incorrect_guesses < max_incorrect:
        print(f"\nWord: {display_word(word, guessed_letters)}")
        print(f"Incorrect guesses: {incorrect_guesses}/{max_incorrect}")
        if guessed_letters:
            print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
            
        guess = input("Guess a letter: ").strip().lower()
        
        # Validation: check if it's a single alphabetic letter
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter from A-Z.")
            continue
            
        # Validation: check if it has already been guessed
        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
            continue
            
        guessed_letters.add(guess)
        
        # Check if the guess is in the word
        if guess in word:
            print(f"Good guess! '{guess}' is in the word.")
            # Check if all letters in the word have been guessed
            if all(letter in guessed_letters for letter in word):
                print(f"\nWord: {display_word(word, guessed_letters)}")
                print(f"Congratulations! You guessed the word '{word}' and won!")
                break
        else:
            incorrect_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.")
            
    else:
        print(f"\nGame Over! You ran out of guesses. The word was '{word}'.")

def main():
    while True:
        play_hangman()
        print("-" * 40)
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again not in ["yes", "y"]:
            print("Thanks for playing! Goodbye.")
            break

if __name__ == "__main__":
    main()
