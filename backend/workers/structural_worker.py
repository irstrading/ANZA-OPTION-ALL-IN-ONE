import asyncio
import logging
from backend.structural_engine.structural_engine import StructuralEngine

async def main():
    logging.basicConfig(level=logging.INFO)
    await StructuralEngine().run()

if __name__ == "__main__":
    asyncio.run(main())
