# makes it so everything only gets printed when the player plays and not when the bot plays
def print_when_player_plays(what_to_print, bot_plays):
    if not bot_plays:
        print(what_to_print)
