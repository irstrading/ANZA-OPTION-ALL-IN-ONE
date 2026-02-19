import redis
import os

class RedisClient:
    def __init__(self):
        host = os.getenv("REDIS_HOST", "localhost")
        port = int(os.getenv("REDIS_PORT", 6379))
        self.client = redis.Redis(host=host, port=port, decode_responses=True)

    def get_client(self):
        return self.client

RAW_SPOT = "raw:spot:{}"
RAW_OPTION = "raw:option:{}:{}"
RAW_OI = "raw:oi:{}:{}"
DERIVED_GREEKS = "derived:greeks:{}"
DERIVED_GEX = "derived:gex:{}"
SIGNAL_BIAS = "signal:bias:{}"
