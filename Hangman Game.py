import random

def hangman():
    # Step 1: Word list (30 words)
    words = [
        "apple", "banana", "grape", "orange", "mango",
        "pineapple", "strawberry", "blueberry", "watermelon", "papaya",
        "kiwi", "pear", "peach", "plum", "cherry",
        "lemon", "apricot", "coconut", "guava", "pomegranate",
        "tiger", "elephant", "giraffe", "lion", "zebra",
        "india", "canada", "brazil", "laptop", "python"
    ]
    
    # Step 2: Pick a random word
    word = random.choice(words)
    word_letters = list(word)  # convert to list for easy manipulation
    
    # Step 3: Display version (with underscores)
    guessed_word = ["_"] * len(word)
    
    guesses_left = 6
    guessed_letters = []
    
    print("🎮 Welcome to Hangman!")
    print("Guess the word:", " ".join(guessed_word))
    
    # Step 4: Game loop
    while guesses_left > 0 and "_" in guessed_word:
        guess = input("Enter a letter: ").lower()
        
        # Prevent repeated guesses
        if guess in guessed_letters:
            print("⚠️ You already guessed that letter!")
            continue
        guessed_letters.append(guess)
        
        # Check guess
        if guess in word_letters:
            print("✅ Good guess!")
            for i, letter in enumerate(word_letters):
                if letter == guess:
                    guessed_word[i] = guess
        else:
            guesses_left -= 1
            print(f"❌ Wrong guess! {guesses_left} guesses left.")
        
        # Show current progress
        print("Word:", " ".join(guessed_word))
    
    # Step 5: End of game
    if "_" not in guessed_word:
        print("🎉 Congratulations! You guessed the word:", word)
    else:
        print("💀 Out of guesses! The word was:", word)

# Run the game
hangman()