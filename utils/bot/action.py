import random


# chooses an action based on the q table and with degrading randomness
def choose_action(state, epsilon, epsilon_decay, q_table):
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
        if epsilon > 0.0005:
            epsilon *= epsilon_decay
        else:
            epsilon = 0
        action = random.choice(["hit", "stand"])
    return action, epsilon
