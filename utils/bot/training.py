# trains the bot by changing the q_table
def train(state_action_list, winner, learn_rate, rewards, q_table, player_hand):
    # checks every action and their result in 1 game
    for single_state_action in state_action_list:
        extra_reward = 0

        try:
            q_table[single_state_action]
        # creates an empty key in the q_table if it doesn't yet exist
        except KeyError:
            q_table[single_state_action] = 0

        # gives an extra reward if another turn is taken after the current turn
        if single_state_action in state_action_list[:-1]:
            extra_reward = 0.2

        if player_hand == "bust" and single_state_action in state_action_list[-1:]:
            extra_reward += -0.2

        # changes the q_table
        q_table[single_state_action] = (
        q_table[single_state_action] + learn_rate * ((rewards[winner] + extra_reward) - q_table[single_state_action]))
    return q_table
