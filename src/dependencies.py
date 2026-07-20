from typing import Annotated

from sqlalchemy.orm import Session
from fastapi import Depends


def get_session():
    engine = "he"

    with Session(engine) as session:
        yield session


SessionDependency = Annotated[Session, Depends(get_session)]
