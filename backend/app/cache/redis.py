from typing import Optional

from redis import Redis

from app.configuration import settings


class RedisSingleton:
    _instance: Optional[Redis] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = Redis(host=settings.REDIS_HOST, port=settings.REDIS_PORT)

        return cls._instance
