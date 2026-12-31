# trains the bot by changing the q_table
def train(state_action_list, winner, learn_rate, rewards, card_location_reward_strength, bust_reward, q_table,
          player_hand):
    # checks every action and their result in 1 game
    for state_action in state_action_list:
        extra_reward = 0

        try:
            q_table[state_action]
        # creates an empty key in the q_table if it doesn't yet exist
        except KeyError:
            q_table[state_action] = 0

        # gives an extra reward if another turn is taken after the current turn
        location = state_action_list.index(state_action)
        extra_reward_weight = abs(location - len(state_action_list) + 1)
        extra_reward += extra_reward_weight * card_location_reward_strength

        if player_hand == "bust" and state_action in state_action_list[-1:]:
            extra_reward += bust_reward

        # changes the q_table
        q_table[state_action] = (
                q_table[state_action] + learn_rate * ((rewards[winner] + extra_reward) - q_table[state_action]))
    return q_table
