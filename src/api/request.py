from sqlalchemy import select

from fastapi import APIRouter

from models.lead import LeadModel
from schemas.lead import PostRequestRegisterIn
from schemas.lead import PostRequestRegisterOut
from dependencies import SessionDependency


router = APIRouter(
    prefix="/requests",
    tags=["requests"],
)


@router.post("register")
def post_requests_register(
    data: PostRequestRegisterIn,
    session: SessionDependency,
) -> PostRequestRegisterOut:
    # найти лида
    lead: LeadModel | None = session.get(LeadModel, data.lead_id)
    if not lead:
        # создать лида
        lead = LeadModel(fullname=data.lead_fullname)
        session.add(lead)
        session.commit()
        session.refresh(lead)

    # Найти всех операторов
    # назначенных на данный источник (бот) в конфигурации.

    # Отфильтровать операторов по условиям:
    # оператор активен;
    # его текущая нагрузка не превышает лимит (по количеству активных лидов/
    #   обращений — на ваше усмотрение, главное описать в README, что именно
    #   вы считаете нагрузкой).
    smt = select()
    result = session.scalar(smt)
    # выбрать оператора по описанным правилам,
    # создать обращение.
    return PostRequestRegisterOut()
