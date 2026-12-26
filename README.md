# BlackJack

## information

With this program it is possible to play blackjack and have a bot learn blackjack.  
This program uses Q learning for the bot learning.

## How to run

### Playing yourself

Run blackjack.py, it will give you your hand, the dealers hand and the choice to draw a card.  
You can pick yes/no to draw a card or not to enter yes you can just press enter, and it will automatically pick yes.  
If you drew a card and didn't bust you get the choice again.
When you don't draw a card or when you bust it will show:  
the dealers turn and the results and asks if you want to play again.

### using the bot

Run the blackjack_bot.ipynb, and run all the codeblocks.  
This will train to bot so your device will be under a load for a short time.  
The notebook will output 3 things: training progres, the Q table and the best action for each state.  
the Q table and the best action for each state are outputted in a dataframe(q_table_df and state_action_df)  

### Configuration
At the moment all the configuration for the bot is in utils/results_and_setup/setup.py.  
The way of configuration will be changed to 3 separate files: bot config, learn output config, game setupg. 
