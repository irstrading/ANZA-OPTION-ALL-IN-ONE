import asyncio
import logging
from backend.strategy_engines.strategy_manager import StrategyManager, BiasEngine
from backend.redis_bus.redis_client import RedisClient

async def main():
    logging.basicConfig(level=logging.INFO)
    redis_client = RedisClient().get_client()
    manager = StrategyManager()
    manager.add_strategy(BiasEngine(redis_client))
    await manager.run()

if __name__ == "__main__":
    asyncio.run(main())
