def bot_config():

    # not trainable

    # the amount of rounds the bot will play
    rounds = 10000000
    # every this amount of rounds info will be printed to the consol
    info_print_rounds = 100000

    # trainable

    # how random the bot will play, default is 0.5, higher = more random
    epsilon = 0.5
    # how  fast epsilon decays: lower number -> faster decay
    epsilon_decay = 0.995
    # how fast the makes changes to the q_table default is 0.1 higher = bigger changes on learning
    learn_rate = 0.025
    # rewards for the bots based on who has won, default = 1, -0.5, -1
    rewards = {"player": 1, "draw": 0, "dealer": -1}
    # increases the reward for when the bot drew cards after the currant hand
    card_location_reward_strength = 0.1
    # decreases reward when the bot had busts
    bust_reward = -0.1
    # adds a reward when the bot has a usable ace so it plays less aggressive
    usable_ace_reward = 0.1

    return rounds, info_print_rounds, epsilon, epsilon_decay, learn_rate, rewards, card_location_reward_strength, bust_reward, usable_ace_reward