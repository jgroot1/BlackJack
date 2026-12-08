from utils.bot.action import state_maker
from utils.bot.training import train
from utils.bot.turn import bot_turn
from utils.gameplay.choice import choice
from utils.gameplay.dealer_turn import dealer_turn
from utils.results_and_setup.setup import one_time_setup, one_time_bot_setup, game_reset_setup
from utils.results_and_setup.player_and_dealer_setup import player_and_dealer_setup
from utils.gameplay.player_turn import player_turn
from utils.results_and_setup.results import results


def blackjack():
    # setup
    bot_plays, deck, suits, wins, rounds, info_print_rounds = one_time_setup()

    # extra setup for the bot
    if bot_plays:
        epsilon, learn_rate, rewards, q_table = one_time_bot_setup()

    # game loop
    play = True
    print_info = False
    while play:

        # let the bot play many times, rounds is how many rounds the bot will play, the rounds for the player is 1
        for round_num in range(rounds):

            # sometimes prints info about the round determined by info_print_rounds, and skips the first round
            if int(round_num/info_print_rounds) == round_num/info_print_rounds and round_num != 0:
                print(f"player winrate: {wins["player"]/round_num}\n"
                      f"draw rate: {wins["draw"]/round_num}\n"
                      f"dealer winrate: {wins["dealer"]/round_num}\n"
                      f"rounds played: {round_num}")


            # resets the cards
            card_values, shuffled_deck = game_reset_setup(deck, suits)

            # draws cards for the player and dealer and checks for blackjack
            player_hand, dealer_hand, shuffled_deck, card_values, start_game, wins = (
                player_and_dealer_setup(shuffled_deck, card_values, bot_plays, wins))

            # starts the turn, and skips if the dealer has blackjack (auto lose)
            if start_game:
                # bot turn
                if bot_plays:
                    # creates the state for the bot
                    state = state_maker(player_hand, dealer_hand, card_values)

                    # the bots turn
                    player_hand, shuffled_deck, card_values, state_action_list, epsilon = bot_turn(
                        player_hand, shuffled_deck, card_values, bot_plays, state, epsilon, q_table)

                # player turn
                elif not bot_plays:
                    player_hand, shuffled_deck, card_values = (
                        player_turn(player_hand, shuffled_deck, card_values, bot_plays))

                # dealers turn
                dealer_hand, shuffled_deck, card_values = (
                    dealer_turn(dealer_hand, shuffled_deck, card_values, player_hand, bot_plays))

                # outputs a winner, the winner value is not in use
                winner, wins = results(player_hand, dealer_hand, card_values, wins, bot_plays)

                # trains the bot
                if bot_plays:
                    q_table = train(state_action_list, winner, learn_rate, rewards, q_table)
                # lets the user play again
                elif not bot_plays:
                    play = choice("play again",
                                  "restarting\n\n--------------- new game ---------------\n",
                                  "exiting")

            # ends the game if the predertermend amout of rounds has been reached
            if bot_plays:
                if round_num == rounds-1:
                    play = False

    if bot_plays:
        print(q_table)
        print(wins)

if __name__ == "__main__":
    blackjack()
