import random


# creates the state of the hand
def state_maker(player_hand, dealer_hand, card_values):
    # looks if the ace in the players hand is worth 11 or 1
    for ace in ["Ace of hearts", "Ace of spades", "Ace of diamonds", "Ace of clubs"]:
        if ace in player_hand and card_values[ace] == 11:
            soft_ace = True
            break
        else:
            soft_ace = False

    # creates the player and dealer values
    player_value = sum(card_values[card] for card in player_hand)
    dealer_value = card_values[dealer_hand[0]]

    state = (player_value, dealer_value, soft_ace)

    return state


# chooses an action based on the q table and with degrading randomness
def choose_action(state, epsilon, q_table):
    # gets the q value for hit and stand for the currant state. (how good the decision is, higher is a better decision)
    # automatically choices if one hasn't been chosen before (,1)
    hit = q_table.get((state, "hit"), 1)
    stand = q_table.get((state, "stand"), 1)

    # compares the q values and outputs the best decision or random if both have the same q value
    if hit > stand:
        action = "hit"
    elif hit < stand:
        action = "stand"
    else:
        action = "random"

    # creates a random decision for randomized training and when the q values of hit and stand are the same
    if random.random() < epsilon or action == "random":
        epsilon *= 0.9995 if epsilon > 0.01 else 0.01
        action = random.choice(["hit", "stand"])
    return action, epsilon

def train(state_action_list, winner, learn_rate, rewards, discount_factor, q_table):
    for single_state_action in state_action_list:
        try:
            q_table[single_state_action]
        except KeyError:
            q_table[single_state_action] = 0
        q_table[single_state_action] = q_table[single_state_action] + learn_rate * (rewards[winner] + discount_factor - q_table[single_state_action])
        return q_table
