from utils.choice import choice
from utils.dealer import dealer_start, dealer_turn
from utils.player_turn import setup_player_turn, player_card_drawing
from utils.results import results
from utils.setup import one_time_setup, one_time_bot_setup, game_reset_setup


def blackjack():
    # setup
    bot_plays, deck, suits, wins = one_time_setup()

    # extra setup for the bot
    if bot_plays:
        epsilon, learn_rate, rewards, discount_factor, q_table = one_time_bot_setup()

    # game loop
    play = True
    while play:

        # resets the cards
        card_values, shuffled_deck = game_reset_setup(deck, suits)

        # dealer draws 2 checks for 21 and shows 1 card
        dealer_hand, shuffled_deck = dealer_start(shuffled_deck, card_values, bot_plays)

        # setup for the players turn
        player_hand, shuffled_deck, card_values, start_player_turn = setup_player_turn(shuffled_deck, card_values, dealer_hand, bot_plays)

        # starts the turn, and skips if the dealer has blackjack (auto lose)
        if start_player_turn:

            # starts the player turn if the player gets a turn (will not get a turn on (dealer)blackjack)
            player_hand, shuffled_deck, card_values = player_card_drawing(player_hand, shuffled_deck, card_values, bot_plays)

            # dealers turn
            dealer_hand, shuffled_deck, card_values = dealer_turn(dealer_hand, shuffled_deck, card_values, player_hand, bot_plays)

            # outputs a winner, the winner value is not in use
            winner = results(player_hand, dealer_hand, card_values, wins, bot_plays)

            # lets the user play again
            play = choice("play again",
                          "restarting\n\n--------------- new game ---------------\n",
                          "exiting")


if __name__ == "__main__":
    blackjack()