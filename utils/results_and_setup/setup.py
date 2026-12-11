import random

from utils.gameplay.choice import choice


# setups for the game

# setup for the game that has to be done 1 time at the beginning
def one_time_setup():
    # lets the user pick between playing themselves or using the bot
    bot_plays = choice("use bot? (n to play yourself)",
                       "training bot",
                       "starting game")
    if bot_plays:
        # the amount of rounds the bot will play
        rounds = 1000000
        # every this amount of rounds info will be printed to the consol
        info_print_rounds = 100000

    # leave all at one
    if not bot_plays:
        rounds = 1
        info_print_rounds = 1

    # setup for the deck
    deck = {"Two": 2, "Three": 3, "Four": 4, "Five": 5, "Six": 6, "Seven": 7, "Eight": 8,
            "Nine": 9, "Ten": 10, "Jack": 10, "Queen": 10, "King": 10, "Ace": 11}
    suits = ["hearts", "diamonds", "clubs", "spades"]
    # setup for the win counter
    wins = {"player": 0, "draw": 0, "dealer": 0}

    return bot_plays, deck, suits, wins, rounds, info_print_rounds


# setup for the bot that has to be done 1 time at the beginning
def one_time_bot_setup():
    # how random the bot will play, default is 0.5, higher = more random
    epsilon = 0.5
    # how fast the makes changes to the q_table default is 0.1 higher = bigger changes on learning
    learn_rate = 0.5
    # rewards for the bots based on who has won, default = 1, -0.5, -1
    rewards = {"player": 1, "draw": 0, "dealer": -1}
    # creates the emtpy q_table
    q_table = {}

    return epsilon, learn_rate, rewards, q_table


# setup that has to be done at the beaning of the game
def game_reset_setup(deck, suits):
    # deck with the card values
    card_values = {f"{card} of {suit}": card_value for suit in suits for card, card_value in deck.items()}

    # create the deck that is being shuffled and the cards get pulled from
    shuffled_deck = random.sample(list(card_values), len(card_values))

    return card_values, shuffled_deck
