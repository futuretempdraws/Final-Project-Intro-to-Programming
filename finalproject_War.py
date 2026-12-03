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
