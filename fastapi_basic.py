import uvicorn
from fastapi import FastAPI, Query, Path, Body, APIRouter, HTTPException, Depends, status
from pydantic import BaseModel

# Создаем объект приложения FastAPI
# Параметр title задает название нашего приложения, которое будет отображаться в документации
app = FastAPI(title="basics")

# Настраиваем роутер с префиксом и тегом
router = APIRouter(
    prefix="/api/v1",  # общий префикс для всех путей в этом роутере
    tags=["Basics"]  # в Swagger UI группа будет помечена тегом "Basics"
)


# --------------------------------------------------------
# Модели
# --------------------------------------------------------
class User(BaseModel):
    """Модель входящих данных пользователя."""
    username: str  # логин пользователя
    email: str  # email пользователя
    age: int  # возраст пользователя


class UserResponse(BaseModel):
    """Модель ответа при создании пользователя."""
    username: str
    email: str
    message: str


# --------------------------------------------------------
# Зависимости
# --------------------------------------------------------
def validate_min_age(min_age: int = 18):
    """Фабрика зависимости: проверяет, что возраст пользователя не меньше min_age."""

    def checker(user: User) -> User:
        if user.age < min_age:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"User must be at least {min_age} years old"
            )
        return user

    return checker


# --------------------------------------------------------
# Эндпоинты
# --------------------------------------------------------
# GET /api/v1/basics?name=...
@router.get("/basics", summary="Приветствие по имени")
async def get_basics(
        name: str = Query(default="Alise", description="Имя пользователя")  # query-параметр
):
    return {"message": f"Hello, {name}!"}


# GET /api/v1/basics/{item_id}?name=...
@router.get("/basics/{item_id}", summary="Получить базовую информацию по item_id")
async def get_basics_item(
        name: str = Query(default="Alise", description="Имя пользователя"),  # query-параметр
        item_id: int = Path(..., description="Идентификатор элемента")  # обязательный path-параметр
):
    return {
        "message": f"Hello, {name}!",
        "description": f"Item number {item_id}"
    }


# POST /api/v1/basics/users
# response_model=UserResponse — в документации и в ответе будет только то, что описано в UserResponse
@router.post("/basics/users", response_model=UserResponse, summary="Создать нового пользователя")
async def create_user(
        user: User = Body(..., description="Данные нового пользователя")
) -> UserResponse:
    # FastAPI автоматически распарсит JSON из тела запроса и провалидирует его по модели User
    return UserResponse(
        username=user.username,
        email=user.email,
        message="User created successfully!"
    )


# POST /api/v1/basics/register
@router.post("/basics/register", summary="Регистрация пользователя с проверкой возраста")
async def register_user(
        user: User = Depends(validate_min_age(min_age=21))  # внедряем зависимость
):
    return {
        "message": f"User {user.username} registered successfully",
        "email": user.email,
        "age": user.age
    }


# Подключаем роутер к основному приложению
app.include_router(router)

# --------------------------------------------------------
# Программный запуск приложения
# --------------------------------------------------------
if __name__ == "__main__":
    uvicorn.run(
        "fastapi_basic:app",  # "<module_name>:<app_instance>"
        host="127.0.0.1",  # адрес, на котором слушаем входящие подключения
        port=8000,  # порт
        reload=True,  # перезагрузка при изменении файлов
        log_level="info"  # уровень логирования
    )
