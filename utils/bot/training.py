# trains the bot by changing the q_table
def train(state_action_list, winner, learn_rate, rewards, q_table):

    # checks every action and their result in 1 game
    for single_state_action in state_action_list:
        try:
            q_table[single_state_action]
        # creates an empty key in the q_table if it doesn't yet exist
        except KeyError:
            q_table[single_state_action] = 0

        # changes the q_table
        q_table[single_state_action] = q_table[single_state_action] + learn_rate * (
                    rewards[winner] - q_table[single_state_action])
    return q_table
