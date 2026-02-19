import asyncio
import random
import time

class MockAngelOneWebSocket:
    def __init__(self, on_tick_callback):
        self.on_tick_callback = on_tick_callback
        self.running = False
        self.spot_price = 22000.0

    async def connect(self):
        self.running = True
        asyncio.create_task(self._simulate_ticks())

    async def _simulate_ticks(self):
        while self.running:
            self.spot_price += random.uniform(-2, 2)
            spot_tick = {"token": "26000", "lp": round(self.spot_price, 2), "ts": int(time.time()), "symbol": "NIFTY"}
            await self.on_tick_callback(spot_tick)

            # Simulate ATM and near-ATM options
            atm = round(self.spot_price / 50) * 50
            for i in range(-2, 3):
                strike = atm + (i * 50)
                for stype in ["CE", "PE"]:
                    price = self._mock_option_price(self.spot_price, strike, stype)
                    await self.on_tick_callback({
                        "symbol": f"NIFTY:{strike}{stype}",
                        "lp": round(price, 2),
                        "oi": random.randint(100000, 1000000),
                        "ts": int(time.time())
                    })

            await asyncio.sleep(1)

    def _mock_option_price(self, spot, strike, stype):
        intrinsic = max(0, spot - strike) if stype == "CE" else max(0, strike - spot)
        return intrinsic + 50 + random.uniform(-5, 5) # extrinsic fallback

    async def stop(self): self.running = False
