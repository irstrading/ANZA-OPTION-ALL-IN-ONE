import asyncio
import json
import logging
import numpy as np
from backend.redis_bus.redis_client import RedisClient, RAW_SPOT, RAW_OPTION, DERIVED_GREEKS, DERIVED_GEX
from backend.greeks_engine.black_scholes import calculate_greeks_vectorized
from backend.greeks_engine.implied_volatility import calculate_iv

class GreeksWorker:
    def __init__(self):
        self.redis_client = RedisClient().get_client()
        self.logger = logging.getLogger("GreeksWorker")

    async def run(self):
        self.logger.info("Greeks Worker started, listening to spot ticks...")
        pubsub = self.redis_client.pubsub()
        pubsub.subscribe("tick:spot:NIFTY")

        for message in pubsub.listen():
            if message['type'] == 'message':
                await self.calculate_all("NIFTY")

    async def calculate_all(self, symbol):
        spot_data = self.redis_client.hgetall(RAW_SPOT.format(symbol))
        if not spot_data: return
        S = float(spot_data["lp"])

        # Scan for options
        keys = self.redis_client.keys(f"raw:option:{symbol}:*")
        if not keys: return

        strikes, types, prices, ois = [], [], [], []
        for key in keys:
            data = self.redis_client.hgetall(key)
            stype = key.split(":")[-1]
            strikes.append(float(stype[:-2]))
            types.append(1 if stype.endswith("CE") else -1)
            prices.append(float(data["lp"]))
            ois.append(int(data.get("oi", 0)))

        T = 7/365.0
        r = 0.07
        ivs = [calculate_iv(p, S, k, T, r, t) for p, k, t in zip(prices, strikes, types)]

        greeks = calculate_greeks_vectorized(S, np.array(strikes), np.full(len(strikes), T), r, np.array(ivs), np.array(types))

        # Calculate GEX
        gex = greeks["gamma"] * np.array(ois) * 50 # NIFTY lot size

        results = {
            "strikes": strikes,
            "delta": greeks["delta"].tolist(),
            "gamma": greeks["gamma"].tolist(),
            "total_gex": float(np.sum(gex))
        }
        self.redis_client.set(DERIVED_GREEKS.format(symbol), json.dumps(results))
        self.redis_client.set(DERIVED_GEX.format(symbol), results["total_gex"])
        self.logger.info(f"Updated Greeks for {symbol}. GEX: {results['total_gex']:.2f}")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(GreeksWorker().run())
