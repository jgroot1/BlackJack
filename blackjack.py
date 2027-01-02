from config import bot_config
from utils.bot.print_info import print_info
from utils.bot.training import train
from utils.bot.turn import bot_turn
from utils.gameplay.choice import choice
from utils.gameplay.dealer_turn import dealer_turn
from utils.gameplay.player_turn import player_turn
from utils.results_and_setup.player_and_dealer_setup import player_and_dealer_setup
from utils.results_and_setup.results import results
from utils.results_and_setup.setup import one_time_setup, game_reset_setup


def blackjack(bot_plays):
    # setup
    deck, suits, wins, rounds = one_time_setup()

    # extra setup for the bot
    if bot_plays:
        q_table = {}
        rounds, info_print_rounds, epsilon, epsilon_decay, learn_rate, rewards, card_location_reward_strength, bust_reward = bot_config()

    # game loop
    play = True
    while play:

        # let the bot play many times, rounds is how many rounds the bot will play, the rounds for the player is 1
        for round_num in range(rounds):
            if bot_plays:
                print_info(wins, info_print_rounds, round_num, q_table)

            # resets the cards
            card_values, shuffled_deck = game_reset_setup(deck, suits)

            # gives starting hand to the player and dealer and checks for blackjack
            player_hand, dealer_hand, shuffled_deck, card_values, start_game, wins = player_and_dealer_setup(
                shuffled_deck, card_values, bot_plays, wins)

            # starts the turn, and skips if the dealer has blackjack (auto lose)
            if start_game:

                # bot turn
                if bot_plays:
                    # the bots turn
                    player_hand, shuffled_deck, card_values, state_action_list, epsilon = bot_turn(
                        player_hand, dealer_hand, shuffled_deck, card_values, bot_plays, epsilon, epsilon_decay,
                        q_table)

                # player turn
                elif not bot_plays:
                    player_hand, shuffled_deck, card_values = player_turn(
                        player_hand, shuffled_deck, card_values, bot_plays)

                # dealers turn
                dealer_hand, shuffled_deck, card_values = dealer_turn(
                    dealer_hand, shuffled_deck, card_values, player_hand, bot_plays)

                # outputs a winner, the winner value is not in use
                winner, wins = results(player_hand, dealer_hand, card_values, wins, bot_plays)

                # trains the bot
                if bot_plays:
                    q_table = train(state_action_list, winner, learn_rate, rewards, card_location_reward_strength,
                                    bust_reward, q_table, player_hand)
                # lets the user play again
                elif not bot_plays:
                    play = choice("play again",
                                  "restarting\n\n--------------- new game ---------------\n",
                                  "exiting")

            # ends the game if the predetermined amount of rounds has been reached
            if bot_plays and round_num == rounds - 1:
                play = False

    if bot_plays:
        # adds a round so the info will get printed bc round 1 is counted as round_num 0
        round_num += 1
        # prints info of the last round
        print_info(wins, info_print_rounds, round_num, q_table)

        # writes the q_table to a file: q_table.txt
        with open("q_table.txt", "w") as f:
            f.write(str(q_table))

        return q_table, wins

    elif not bot_plays:
        return None


if __name__ == "__main__":
    blackjack(False)
