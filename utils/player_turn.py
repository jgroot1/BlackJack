from utils.ace_converter import ace_converter
from utils.choice import choice
from utils.print_when_player_plays import print_when_player_plays


# player turn loop
def player_turn(player_hand, shuffled_deck, card_values, bot_plays):
    while True:

        # prints hand
        player_value = sum(card_values[card] for card in player_hand)
        print_when_player_plays(
            "---------- current hand ----------\n"
            f"hand: {", ".join(player_hand)}\n"
            f"Hand value: {player_value}\n",
            bot_plays)

        # ends the player turn if the hand is above 21 and there is not an ace that can be converted into a 1
        if player_value > 21:
            ace_converter(player_hand, card_values, bot_plays)
            player_value = sum(card_values[card] for card in player_hand)

            if player_value > 21:
                player_hand = "bust"
                print_when_player_plays("---bust!---", bot_plays)
                return player_hand, shuffled_deck, card_values

        # choice for drawing card
        if player_value <= 21:
            draw_card = choice("draw a card?", "drawing card\n", "standing\n")

            # draws card
            if draw_card:
                print_when_player_plays(f"{shuffled_deck[0]} drawn\n", bot_plays)
                player_hand += [shuffled_deck.pop(0)]

            # quits on blackjack, bust and stand
            if not draw_card:
                print_when_player_plays(
                    "---------- player final hand ----------\n"
                    f"hand: {", ".join(player_hand)}\n"
                    f"hand value: {player_value}\n",
                    bot_plays)
                return player_hand, shuffled_deck, card_values
