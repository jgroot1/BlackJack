def bot_config():
    """Configuration that changes how the bot runs
    the bottom settings can also be trained """
    # not trainable

    # the amount of rounds the bot will play
    rounds: int = 1_000_000
    # every this amount of rounds info will be printed to the consol
    info_print_rounds: int = 100_000

    # trainable

    # how random the bot will play, default is 0.5, higher = more random
    epsilon: float = 0.5
    # how  fast epsilon decays: lower number -> faster decay
    epsilon_decay: float = 0.995
    # how fast the makes changes to the q_table default is 0.1 higher = bigger changes on learning
    learn_rate: float = 0.025
    # rewards for the bots based on who has won, default = 1, -0.5, -1
    rewards: dict = {"player": 1, "draw": 0, "dealer": -1}
    # increases the reward for when the bot drew cards after the currant hand
    card_location_reward_strength: float = 0.1
    # decreases reward when the bot had busts
    bust_reward: float = -0.1

    return rounds, info_print_rounds, epsilon, epsilon_decay, learn_rate, rewards, card_location_reward_strength, bust_reward
