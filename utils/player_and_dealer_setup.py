from utils.print_when_player_plays import print_when_player_plays


# draws 2 cards for the  player and dealer checks for 21 and shows only the first card for the dealer
def player_and_dealer_setup(shuffled_deck, card_values, bot_plays):
    start_player_turn = True
    # gives 2 cards to the player and dealer
    dealer_hand, player_hand = shuffled_deck[:2], shuffled_deck[:2]
    shuffled_deck = shuffled_deck[4:]
    player_value = sum(card_values[card] for card in player_hand)
    dealer_value = sum(card_values[card] for card in dealer_hand)

    # prints the dealers hand
    print_when_player_plays(f"----------dealer hand ---------", bot_plays)

    # checks for and skips dealer turn on blackjack, the player will still be checked for blackjack
    if dealer_value == 21:
        print_when_player_plays(
            "dealer has blackjack\n"
            f"dealer hand: {" and ".join(dealer_hand)}\n",
            bot_plays)
        dealer_hand = "blackjack"
        start_player_turn = False

    # prints the dealers card
    else:
        print_when_player_plays(
            f"dealer hand {dealer_hand[0]}\n"
            f"Dealer hand value {card_values[dealer_hand[0]]}\n",
            bot_plays)

    # checks for and skips player turn on blackjack
    if player_value == 21:
        player_hand = "blackjack"
        print_when_player_plays("--- Blackjack!---\n", bot_plays)
        start_player_turn = False

    return player_hand, dealer_hand, shuffled_deck, card_values, start_player_turn
