class Setting:
    def __init__(self, name: str, default_value: float,trained_value: float, max_value: int, min_value: int):
        self.name = name
        self.default_value = default_value
        self.trained_value = trained_value # no training has been done so this will be 0
        self.max_value = max_value
        self.min_value = min_value

    def train(self):
        print("Training Setting")
        high_num = (self.trained_value + self.max_value)/2
        low_num = (self.trained_value + self.min_value)/2

        """
        winrate_high_num = train_bot_with_high_setting
        winrate_low_num = train_bot_with_low_setting
        winrate_current_num = train_bot_with_currant_setting
        
        take the num of the higher winrate, if the trained_num is the best keep tat and lower the learn_rate
        
        trained_num = trained_num + learn_rate * (winner_num - trained_num)
        
        learn_rate decays over time
        """

    def __str__(self) -> str:
        return f"{self.name}: default value {self.default_value} trained value {self.trained_value} max value {self.max_value}, min value {self.min_value}"


epsilon = Setting("epsilon", 0.5, 0, 1, 0)
multiple_card_drawing_reward = Setting("multiple_card_drawing_reward", 0.1, 0, 5, 0)

