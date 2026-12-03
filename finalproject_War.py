'''
    --- DEVELOPER NOTES ---
    This is a project for Intro to Programming.
    This is based on the card game War.
    In War, you draw and place cards with a face down deck, and whoever has the highest rank wins.
    If there are two cards of the same rank, you play more cards, and whoever wins the highest rank gets all of those cards.
    I've made a house rule for the specific war conditions, since I couldn't figure out the exact code for the exact rules.
'''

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