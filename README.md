# BlackJack

## information

With this program it is possible to play blackjack and have a bot learn blackjack.  
This program uses Q learning for the bot learning.

---

## How to run

### Playing yourself

Run blackjack.py, it will give you your hand, the dealers hand and the choice to draw a card.  
You can pick yes/no to choose whether you want to draw a card or not. you can just enter y or n in the prompt.  
To enter yes you can just press enter, and it will automatically pick yes,
this might not work depending on way the program is run.  
If you drew a card and didn't bust you get the choice again.
When you don't draw a card or when you bust it will show:  
the dealers turn and the results and asks if you want to play again.

### using the bot

Run the blackjack_bot.ipynb, and run all the codeblocks.  
This will train to bot so your device will be under a load for a short time.  
The notebook will output 3 things: training progres, the Q table and the best action for each state.  
the Q table and the best action for each state are outputted in a dataframe(q_table_df and state_action_df)  

#### Running the .ipynb file

Go to the [official jupyter site](https://jupyter.org/try-jupyter/tree/) 
and copy the whole unzipped file in here and open the blackjack_bot.ipynb file.  
Press the restart the kernel and run all cells button at the top of the page it looks like this: 
![button](readme_images/Restart_the_kernel_and_run_al_the_cells_button.png)  
All the outputs should now be outputted under the codeblocks, not all codeblocks have on output.

---

### Configuration
At the moment all the configuration for the bot is in utils/results_and_setup/setup.py.  
The way of configuration will be changed to 3 separate files: bot config, learn output config, game setup. 
