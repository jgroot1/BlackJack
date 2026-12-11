# prints information about the bot learning progres
def print_info(wins, info_print_rounds, round_num, q_table):
    # sometimes prints info about the round determined by info_print_rounds, and skips the first round
    if int(round_num / info_print_rounds) == round_num / info_print_rounds and round_num != 0:
        print(f"Winrate: "
              f"player: {wins["player"] / round_num} "
              f"draw: {wins["draw"] / round_num} "
              f"dealer: {wins["dealer"] / round_num}\n"
              f"rounds played: {round_num}\n")
        # writes the q_table to a file: q_table.txt
        with open("q_table.txt", "w") as f:
            f.write(str(round_num))
