from fastapi import APIRouter


router = APIRouter(
    prefix="/operators",
    tags=["operators"],
)


@router.post("/create")
def post_operators_create():
    """Создание оператора."""


@router.get("/get")
def get_operators_get():
    """Просмотр списка операторов."""


@router.patch("/update")
def patch_operators_update():
    """Управление лимитом нагрузки и активностью оператора."""
