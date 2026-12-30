import random

# setups for the game

# setup for the game that has to be done 1 time at the beginning
def one_time_setup():

    # this is made so the bot can play many rounds, to changed that use config.py
    rounds = 1

    # setup for the deck
    deck = {"Two": 2, "Three": 3, "Four": 4, "Five": 5, "Six": 6, "Seven": 7, "Eight": 8,
            "Nine": 9, "Ten": 10, "Jack": 10, "Queen": 10, "King": 10, "Ace": 11}
    suits = ["hearts", "diamonds", "clubs", "spades"]
    # setup for the win counter
    wins = {"player": 0, "draw": 0, "dealer": 0}

    return deck, suits, wins, rounds


# setup that has to be done at the beaning of the game
def game_reset_setup(deck, suits):
    # deck with the card values
    card_values = {f"{card} of {suit}": card_value for suit in suits for card, card_value in deck.items()}

    # create the deck that is being shuffled and the cards get pulled from
    shuffled_deck = random.sample(list(card_values), len(card_values))

    return card_values, shuffled_deck
