import redis

redis_client = redis.Redis(host="13.215.47.62", port=6379, db=0)


class RedisClient:
    def __init__(self):
        self.client = redis_client

    async def get_key(self, key: str):
        return self.client.get(key)

    async def set_key(self, key: str, value: str):
        self.client.set(key, value, ex=60)
