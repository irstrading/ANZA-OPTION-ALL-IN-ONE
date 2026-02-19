import asyncio
from backend.market_data.market_data_engine import MarketDataEngine
if __name__ == "__main__":
    asyncio.run(MarketDataEngine().start())
