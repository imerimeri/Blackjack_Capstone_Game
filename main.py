#*********************** The Blackjack Capstone Game ***********************

import random

def calculate_sum(cards):
    total = sum(cards)
    # Adjust for Ace (11 → 1 if over 21)
    if 11 in cards and total > 21:
        cards.remove(11)
        cards.append(1)
        total = sum(cards)
    return total


cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

while True:
    play_or_not = input("Type 'P' to play, or 'Q' to quit: ").upper()
    if play_or_not == 'Q':
        print("Goodbye!")
        break
    elif play_or_not != 'P':
        print("Invalid input.")
        continue

    my_cards = [random.choice(cards), random.choice(cards)]
    opponents_cards = [random.choice(cards), random.choice(cards)]

    game_over = False

    while not game_over:
        print(f"\nYour cards: {my_cards}, current score: {calculate_sum(my_cards)}")
        print(f"Opponent's first card: {opponents_cards[0]}")

        if calculate_sum(my_cards) > 21:
            print("You went over 21. You lose 😭")
            game_over = True
            break

        choice = input("Type 'A' to add a card, or 'F' to finish: ").upper()

        if choice == 'A':
            my_cards.append(random.choice(cards))
        else:
            # Opponent draws until score >= 17
            while calculate_sum(opponents_cards) < 17:
                opponents_cards.append(random.choice(cards))

            print(f"\nYour final hand: {my_cards}, final score: {calculate_sum(my_cards)}")
            print(f"Opponent's final hand: {opponents_cards}, final score: {calculate_sum(opponents_cards)}")

            my_score = calculate_sum(my_cards)
            opp_score = calculate_sum(opponents_cards)

            if opp_score > 21 or (my_score <= 21 and my_score > opp_score):
                print("You win! 🏆")
            elif my_score == opp_score:
                print("Draw! 😐")
            else:
                print("You lose 😢")

            game_over = True
