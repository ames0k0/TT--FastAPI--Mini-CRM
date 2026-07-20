from typing import Annotated

from pydantic import BaseModel
from fastapi import Query


class PostRequestRegisterIn(BaseModel):
    lead_id = Annotated[
        int,
        Query(
            gt=0,
            description="Идентификатор лида",
        ),
    ]
    lead_fullname = Annotated[
        str,
        Query(
            gt=0,
            description="ФИО лида",
        )
    ]
    source_id = Annotated[
        int,
        Query(
            gt=0,
            description="Идентификатор источника",
        ),
    ]


class PostRequestRegisterOut(BaseModel):
    """"""
    name: str | None = None
