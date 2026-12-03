"""
--- DEVELOPER NOTES ---
This is a project for Intro to Programming.
This is based on the card game War.
In War, you draw and place cards with a face down deck, and whoever has the highest rank wins.
If there are two cards of the same rank, you play more cards, and whoever wins the highest rank gets all of those cards.
I've made a house rule for the specific war conditions, since I couldn't figure out the exact code for the exact rules.
"""

import random
import sys
from time import sleep

# --- Variables ---
rank_names = {
    2: "2",
    3: "3",
    4: "4",
    5: "5",
    6: "6",
    7: "7",
    8: "8",
    9: "9",
    10: "10",
    11: "Jack",
    12: "Queen",
    13: "King",
    14: "Ace",
}
user_name = "Placeholder"
round_counter = 0
user_response = ""

# --- Output Terminal Variables ---
GREEN_TEXT_BRIGHT = "\033[92m"  # bright green text
RED_TEXT_BRIGHT = "\033[91m"
ITALIC_ON = "\033[3m"  # turns on italics only
ITALIC_OFF = "\033[23m"  # turns off italics only
RESET = "\033[0m"  # reset everything


# --- Functions ---
def generate_list():
    global deck_suits
    global deck_nums

    deck_list = []
    deck_suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    deck_nums = [
        2,
        3,
        4,
        5,
        6,
        7,
        8,
        9,
        10,
        11,
        12,
        13,
        14,
    ]  # 11 through 13 is letter ranks, 14 is Ace to score highest

    for suits in deck_suits:
        for nums in deck_nums:
            deck_list.append((suits, nums))
    return deck_list


def get_top_user_card(deck):
    global top_user_card
    top_user_card = deck.pop()
    return top_user_card


def get_top_computer_card(deck):
    global top_computer_card
    top_computer_card = deck.pop()
    return top_computer_card


def dot_loop(loop_number, sleep_interval):
    for _ in range(loop_number):
        print(
            ".", end="", flush=True
        )  # learned that flush won't keep everything in memory, and print each dot one at a time
        sleep(sleep_interval)
    print(" ")


# easy to call function if the computer wins
def computer_wins():
    print("Game over! Computer wins!")


# easy to call function if the user wins
def user_wins():
    print(f"Game over! {user_name} wins!")


# tie game call
def tie_game():
    print(f"Game over! {user_name} and the computer have tied!")


# gets and returns the length of a deck
def deck_length(deck):
    return len(deck)


# --- Setting up Decks ---
starting_game_deck = generate_list()
random.shuffle(starting_game_deck)
user_game_deck = starting_game_deck[:26]
computer_game_deck = starting_game_deck[26:]

# --- Initial run in Output Terminal ---
print(f"{GREEN_TEXT_BRIGHT}Welcome to a game of war! The card game of course...{RESET}")
dot_loop(3, 0.9)
print(f"{GREEN_TEXT_BRIGHT}First, let's start off with your name!{RESET}")
sleep(1.5)
print(
    f"{GREEN_TEXT_BRIGHT}What {ITALIC_ON}is{ITALIC_OFF} your name? Just a first name will do.{RESET}"
)
user_name = input("NAME: ")
dot_loop(5, 0.9)
print(
    f"{GREEN_TEXT_BRIGHT}Great! {ITALIC_ON}{user_name}{ITALIC_OFF}, why don't we get this game started? I'll play as the computer.{RESET}"
)
sleep(1.5)
print(f"{RED_TEXT_BRIGHT}Have fun!{RESET}")
sleep(1.5)

print(" --- STARTING GAME --- ")
dot_loop(3, 1)

# --- Main Game Loop ---
while True:
    if len(user_game_deck) == 0:
        computer_wins()
        break
    if len(computer_game_deck) == 0:
        user_wins()
        break

    # --- Create or reset War piles ---
    user_war_pile = []
    computer_war_pile = []

    round_counter += 1
    print(f" --- ROUND {round_counter} --- ")

    print(
        f"{user_name}, you have {deck_length(user_game_deck)} cards in your deck this round."
    )
    print(
        f"The computer has {deck_length(computer_game_deck)} cards in its deck this round."
    )

    print("Enter nothing to play a card, enter quit to stop the game.")
    while True:
        user_response = input("ENTER: ")
        if not user_response.strip():
            break
        elif user_response.strip().lower() == "quit":
            print("Stopping program...")
            sleep(random.randint(2, 3))
            sys.exit()
        else:
            print("Not valid! Sorry.")
            print("Enter nothing to play a card, enter quit to stop the game.")
            continue

    get_top_user_card(user_game_deck)
    get_top_computer_card(computer_game_deck)

    user_rank = top_user_card[1]
    computer_rank = top_computer_card[1]

    user_rank_value = rank_names[user_rank]
    computer_rank_value = rank_names[computer_rank]

    print(f"{user_name} plays a(n) {user_rank_value} of {top_user_card[0]}...")
    print(f"Computer plays a(n) {computer_rank_value} of {top_computer_card[0]}...")

    if user_rank > computer_rank:
        print(f"{user_name} wins the round!")
        user_game_deck.insert(0, top_user_card)
        user_game_deck.insert(0, top_computer_card)
    elif computer_rank > user_rank:
        print("Computer wins the round!")
        computer_game_deck.insert(0, top_computer_card)
        computer_game_deck.insert(0, top_user_card)
    else:  # war starts
        while True:
            if (
                len(user_game_deck) >= 4 and len(computer_game_deck) >= 4
            ):  # if both players have enough cards to start a war...
                for _ in range(4):
                    user_war_pile.append(user_game_deck.pop())
                    computer_war_pile.append(computer_game_deck.pop())
            # Cases where either one has enough or none.
            elif len(user_game_deck) < 4 and len(computer_game_deck) >= 4:
                computer_wins()
                sys.exit()
            elif len(user_game_deck) >= 4 and len(computer_game_deck) < 4:
                user_wins()
                sys.exit()
            elif len(user_game_deck) < 4 and len(computer_game_deck) < 4:
                tie_game()
                sys.exit()

            if (
                user_war_pile[-1][1] > computer_war_pile[-1][1]
            ):  # user wins comparison, then all cards are put into the user's deck
                print(f"{user_name} wins the round!")
                user_game_deck.insert(0, top_user_card)
                user_game_deck.insert(0, top_computer_card)
                for card in user_war_pile:
                    user_game_deck.append(card)
                for card in computer_war_pile:
                    user_game_deck.append(card)
                break
            elif (
                computer_war_pile[-1][1] > user_war_pile[-1][1]
            ):  # computer wins comparison, then all cards are put into the computer's deck
                print("Computer wins the round!")
                computer_game_deck.insert(0, top_user_card)
                computer_game_deck.insert(0, top_computer_card)
                for card in user_war_pile:
                    computer_game_deck.append(card)
                for card in computer_war_pile:
                    computer_game_deck.append(card)
                break
            else:
                continue
