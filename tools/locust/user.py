from locust import User, between


class LocustBaseUser(User):
    """
    Базовый вирутальный пользователь Locust, от которого наследуются все сценарии.
    """
    host = "localhost"
    abstract = True
    wait_time = between(1, 3)
