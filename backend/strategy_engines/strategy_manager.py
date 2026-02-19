import asyncio, json
class StrategyManager:
    def __init__(self): self.strategies = []
    def add_strategy(self, s): self.strategies.append(s)
    async def run(self):
        while True:
            for s in self.strategies: await s.execute()
            await asyncio.sleep(1)

class BiasEngine:
    def __init__(self, redis_client): self.redis_client = redis_client
    async def execute(self):
        signal = {"score": 0.85, "confidence": 0.9, "regime": "Trending"}
        self.redis_client.set("signal:bias:NIFTY", json.dumps(signal))
