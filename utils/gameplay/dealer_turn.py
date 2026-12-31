from utils.gameplay.ace_converter import ace_converter


# the turn for the dealer
def dealer_turn(dealer_hand, shuffled_deck, card_values, player_hand, bot_plays):
    # skips dealer turn if the dealer has blackjack or player is bust
    if dealer_hand == "blackjack" or player_hand == "bust":
        return dealer_hand, shuffled_deck, card_values

    # start dealer turn
    dealer_value = sum(card_values[card] for card in dealer_hand)
    if not bot_plays:
        print("----------dealer turn ---------\n"
              f"dealer hand {", ".join(dealer_hand)}\n"
              f"dealer value {dealer_value}")

    while True:
        # dealer draws while total card value of the dealer lower than 16
        if dealer_value <= 16:

            if not bot_plays:
                print(f"dealer draws {shuffled_deck[0]}\n")

            dealer_hand += [shuffled_deck.pop(0)]
            dealer_value = sum(card_values[card] for card in dealer_hand)
            if not bot_plays:
                print("----------dealer hand ---------\n"
                      f"dealer hand {", ".join(dealer_hand)}\n"
                      f"dealer value {dealer_value}\n")

        # handling hand values higher than 21 with aces
        if dealer_value > 21:
            ace_converter(dealer_hand, card_values, bot_plays)
            dealer_value = sum(card_values[card] for card in dealer_hand)

            # dealer goes bust on higher numbers than 21
            if dealer_value > 21:

                if not bot_plays:
                    print("dealer bust!")

                dealer_hand = "bust"
                return dealer_hand, shuffled_deck, card_values

        # dealer stands on 17 and higher
        elif dealer_value >= 17:

            if not bot_plays:
                print(f"dealer stands on {dealer_value}")

            return dealer_hand, shuffled_deck, card_values
