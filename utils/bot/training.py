def train(state_action_list, winner, learn_rate, rewards, discount_factor, q_table):
    for single_state_action in state_action_list:
        try:
            q_table[single_state_action]
        except KeyError:
            q_table[single_state_action] = 0
        q_table[single_state_action] = q_table[single_state_action] + learn_rate * (rewards[winner] + discount_factor - q_table[single_state_action])
        return q_table
