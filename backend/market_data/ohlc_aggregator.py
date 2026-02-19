import time
from collections import defaultdict

class OHLCAggregator:
    def __init__(self, interval=60):
        self.interval = interval
        self.data = defaultdict(lambda: {"open": None, "high": -float('inf'), "low": float('inf'), "close": None, "volume": 0})
        self.last_interval = {}

    def add_tick(self, symbol, price, volume=0):
        current_time = int(time.time())
        interval_start = (current_time // self.interval) * self.interval

        candle = self.data[symbol]
        if candle["open"] is None:
            candle["open"] = price
        candle["high"] = max(candle["high"], price)
        candle["low"] = min(candle["low"], price)
        candle["close"] = price
        candle["volume"] += volume

        if symbol in self.last_interval and self.last_interval[symbol] != interval_start:
            # Interval changed, return the completed candle
            completed_candle = self.data[symbol].copy()
            completed_candle["timestamp"] = self.last_interval[symbol]
            # Reset for new interval
            self.data[symbol] = {"open": price, "high": price, "low": price, "close": price, "volume": 0}
            self.last_interval[symbol] = interval_start
            return completed_candle

        self.last_interval[symbol] = interval_start
        return None
