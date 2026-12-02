from utils.ace_converter import ace_converter
from utils.print_when_player_plays import print_when_player_plays


# draws 2 cards for the dealer checks for 21 and shows only the first card
def dealer_start(shuffled_deck, card_values, bot_plays):
    # gives 2 cards to the dealer
    dealer_hand = shuffled_deck[:2]
    shuffled_deck = shuffled_deck[2:]
    print_when_player_plays(f"----------dealer hand ---------", bot_plays)

    # checks for 21
    if card_values[dealer_hand[0]] + card_values[dealer_hand[1]] == 21:
        print_when_player_plays(
            "dealer has blackjack\n"
            f"dealer hand: {" and ".join(dealer_hand)}\n",
            bot_plays)
        dealer_hand = "blackjack"

    # prints the dealers card
    else:
        print_when_player_plays(
            f"dealer hand {dealer_hand[0]}\n"
            f"Dealer hand value {card_values[dealer_hand[0]]}\n",
            bot_plays)

    return dealer_hand, shuffled_deck


# the turn for the dealer
def dealer_turn(dealer_hand, shuffled_deck, card_values, player_hand, bot_plays):
    # skips dealer turn if the dealer has blackjack or player is bust
    if dealer_hand == "blackjack" or player_hand == "bust":
        return dealer_hand, shuffled_deck, card_values

    # start dealer turn
    dealer_value = sum(card_values[card] for card in dealer_hand)
    print_when_player_plays(
        "----------dealer turn ---------\n"
        f"dealer hand {", ".join(dealer_hand)}\n"
        f"dealer value {dealer_value}",
        bot_plays)

    while True:
        # dealer draws while total card value of the dealer lower than 16
        if dealer_value <= 16:
            print_when_player_plays(f"dealer draws {shuffled_deck[0]}\n", bot_plays)

            dealer_hand += [shuffled_deck.pop(0)]
            dealer_value = sum(card_values[card] for card in dealer_hand)

            print_when_player_plays(
                "----------dealer hand ---------\n"
                f"dealer hand {", ".join(dealer_hand)}\n"
                f"dealer value {dealer_value}\n",
                bot_plays)

        # handling hand values higher than 21 with aces
        if dealer_value > 21:
            ace_converter(dealer_hand, card_values, bot_plays)
            dealer_value = sum(card_values[card] for card in dealer_hand)

            # dealer goes bust on higher numbers than 21
            if dealer_value > 21:
                print_when_player_plays("dealer bust!", bot_plays)
                dealer_hand = "bust"
                return dealer_hand, shuffled_deck, card_values

        # dealer stands on 17 and higher
        elif dealer_value >= 17:
            print_when_player_plays(f"dealer stands on {dealer_value}", bot_plays)
            return dealer_hand, shuffled_deck, card_values
