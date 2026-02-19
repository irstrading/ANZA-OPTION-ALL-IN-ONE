class StrikeManager:
    def __init__(self, step=50, window=10):
        self.step = step
        self.window = window
        self.current_atm = None

    def get_atm(self, spot_price):
        return round(spot_price / self.step) * self.step

    def get_strike_window(self, spot_price):
        atm = self.get_atm(spot_price)
        strikes = []
        for i in range(-self.window, self.window + 1):
            strike = atm + (i * self.step)
            strikes.append(f"{strike}CE")
            strikes.append(f"{strike}PE")
        return atm, strikes
