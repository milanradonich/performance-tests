from locust import User, between

from config import settings


class LocustBaseUser(User):
    """
    Базовый вирутальный пользователь Locust, от которого наследуются все сценарии.
    """
    host = "localhost"
    abstract = True
    wait_time = between(
        min_wait=settings.locust_user.wait_time_min,
        max_wait=settings.locust_user.wait_time_max
    )
