from utils.gameplay.ace_converter import ace_converter
from utils.bot.action import choose_action

def bot_turn(player_hand, shuffled_deck, card_values, bot_plays, state, epsilon, q_table):
    state_action_list = []

    while True:
        player_value = sum(card_values[card] for card in player_hand)

        if player_value <= 21:
            action, epsilon = choose_action(state, epsilon, q_table)
            state_action_list += [(state, action)]

            if action == "hit":
                draw_card = True

            elif action == "stand":
                return player_hand, shuffled_deck, card_values, state_action_list, epsilon

            # draws card
            if draw_card:
                player_hand += [shuffled_deck.pop(0)]

            # ends the bots turn if the hand is above 21 and there is not an ace that can be converted into a 1
        if player_value > 21:
            ace_converter(player_hand, card_values, bot_plays)
            player_value = sum(card_values[card] for card in player_hand)

            # checks for and ends turn on bust
            if player_value > 21:
                player_hand = "bust"
                return player_hand, shuffled_deck, card_values, state_action_list, epsilon
