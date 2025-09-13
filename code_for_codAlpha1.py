import random


word_list = ['applie', 'beutiful', 'potato', 'orange', 'python']
lives = 6


chosen_word = random.choice(word_list)
print("The chosen word has", len(chosen_word), "letters.")


display = []
for i in range(len(chosen_word)):
    display += "_"
print(" ".join(display))

game_over = False

while not game_over:
    guessed_letter = input('Guess a letter: ').lower()

    
    correct_guess = False

    for position in range(len(chosen_word)):
        letter = chosen_word[position]
        if letter == guessed_letter:
            display[position] = guessed_letter
            correct_guess = True

    
    if not correct_guess:
        lives -= 1
        print(f"Wrong guess. Lives left: {lives}")

    
    print(" ".join(display))

    
    if "_" not in display:
        print(" You win! The word was:", chosen_word)
        game_over = True

    
    if lives == 0:
        print(" You lose! The word was:", chosen_word)
        game_over = True


