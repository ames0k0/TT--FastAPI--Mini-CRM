from fastapi import FastAPI

from api import operator
from api import request
from api import source
from api import stats


app = FastAPI()

app.include_router(operator.router)
app.include_router(request.router)
app.include_router(source.router)
app.include_router(stats.router)
