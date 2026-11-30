from locust import User, between
from clients.grpc.gateway.locust import GatewayGRPCTaskSet


class LocustBaseUser(User):
    """
    Базовый вирутальный пользователь Locust, от которого наследуются все сценарии.
    """
    host = "localhost"
    abstract = True
    wait_time = between(1, 3)