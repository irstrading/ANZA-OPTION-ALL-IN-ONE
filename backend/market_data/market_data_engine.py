import asyncio
import json
import logging
from backend.market_data.websocket_client import MockAngelOneWebSocket
from backend.redis_bus.redis_client import RedisClient, RAW_SPOT, RAW_OPTION
from backend.market_data.strike_manager import StrikeManager
from backend.market_data.ohlc_aggregator import OHLCAggregator

class MarketDataEngine:
    def __init__(self):
        self.redis_client = RedisClient().get_client()
        self.ws = MockAngelOneWebSocket(self.on_tick)
        self.strike_manager = StrikeManager()
        self.ohlc = OHLCAggregator(interval=60)
        self.logger = logging.getLogger("MarketDataEngine")

    async def on_tick(self, tick):
        symbol = tick.get("symbol")
        lp = tick.get("lp")
        ts = tick.get("ts")

        if symbol == "NIFTY":
            # Update Spot
            self.redis_client.hset(RAW_SPOT.format("NIFTY"), mapping={"lp": lp, "ts": ts})
            self.redis_client.publish("tick:spot:NIFTY", json.dumps(tick))

            # Aggregate OHLC
            candle = self.ohlc.add_tick("NIFTY", lp)
            if candle:
                self.redis_client.hset(f"raw:ohlc:NIFTY:1m", mapping=candle)
                self.redis_client.publish("ohlc:NIFTY:1m", json.dumps(candle))

        elif ":" in symbol:
            base, strike_type = symbol.split(":")
            self.redis_client.hset(RAW_OPTION.format(base, strike_type), mapping={"lp": lp, "ts": ts, "oi": tick.get("oi", 0)})

    async def start(self):
        self.logger.info("Starting Market Data Engine")
        await self.ws.connect()
        while True:
            await asyncio.sleep(10)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(MarketDataEngine().start())
