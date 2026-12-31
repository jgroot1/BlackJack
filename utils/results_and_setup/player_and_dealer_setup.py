# draws 2 cards for the  player and dealer checks for 21 and shows only the first card for the dealer
def player_and_dealer_setup(shuffled_deck, card_values, bot_plays, wins):
    start_game = True
    # gives 2 cards to the player and dealer
    dealer_hand, player_hand = shuffled_deck[:2], shuffled_deck[2:4]
    shuffled_deck = shuffled_deck[4:]

    player_value = sum(card_values[card] for card in player_hand)
    dealer_value = sum(card_values[card] for card in dealer_hand)

    # prints the dealers hand
    if not bot_plays:
        print(f"----------dealer hand ---------")

    # checks for and skips dealer turn on blackjack, the player will still be checked for blackjack
    if dealer_value == 21:

        if not bot_plays:
            print("dealer has blackjack\n"
                  f"dealer hand: {" and ".join(dealer_hand)}\n")
        dealer_hand = "blackjack"
        start_game = False

    # prints the dealers card
    else:
        if not bot_plays:
            print(f"dealer hand {dealer_hand[0]}\n"
                  f"Dealer hand value {card_values[dealer_hand[0]]}\n")

    # checks for and skips player turn on blackjack
    if player_value == 21:
        player_hand = "blackjack"

        if not bot_plays:
            print("--- Blackjack!---\n")

        start_game = False

    # gives the winner when the game is skipped
    if not start_game:
        match player_hand, dealer_hand:
            case "blackjack", "blackjack":
                winner = "draw"
            case "blackjack", _:
                winner = "player"
            case _, "blackjack":
                winner = "dealer"
        wins[winner] += 1

    return player_hand, dealer_hand, shuffled_deck, card_values, start_game, wins
