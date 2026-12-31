from utils.bot.action import choose_action
from utils.gameplay.ace_converter import ace_converter


# the turn of the bot
def bot_turn(player_hand, dealer_hand, shuffled_deck,
             card_values, bot_plays, epsilon, epsilon_decay, q_table):
    state_action_list = []

    # loops the turn until its over
    while True:
        # creates the state of the game
        # looks if the ace in the players hand is worth 11 or 1, and quits the loop when it finds a usable_ace
        for ace in ["Ace of hearts", "Ace of spades", "Ace of diamonds", "Ace of clubs"]:
            if ace in player_hand and card_values[ace] == 11:
                usable_ace = True
                break
            else:
                usable_ace = False

        # creates the player and dealer values
        player_value = sum(card_values[card] for card in player_hand)
        dealer_value = card_values[dealer_hand[0]]

        # creates the state
        state = (player_value, dealer_value, usable_ace)

        # chooses an action if the hand value is 21 or smaller
        if player_value <= 21:
            action, epsilon = choose_action(state, epsilon, epsilon_decay, q_table)
            state_action_list += [(state, action)]

            # draws card on hit
            if action == "hit":
                player_hand += [shuffled_deck.pop(0)]

            # ends the turn on stand
            elif action == "stand":
                return player_hand, shuffled_deck, card_values, state_action_list, epsilon

        # ends the bots turn if the hand is above 21 and there is not an ace that can be converted into a 1
        if player_value > 21:
            ace_converter(player_hand, card_values, bot_plays)
            player_value = sum(card_values[card] for card in player_hand)

            # checks for and ends turn on bust
            if player_value > 21:
                player_hand = "bust"
                return player_hand, shuffled_deck, card_values, state_action_list, epsilon
