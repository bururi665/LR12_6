from datetime import date
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ParentIn(BaseModel):
    name: str = Field(min_length=2, max_length=120)


class ParentOut(ParentIn):
    model_config = ConfigDict(from_attributes=True)
    id: int


class DealIn(BaseModel):
    parent_id: int = Field(gt=0)
    title: str = Field(min_length=2, max_length=120)
    amount: float = Field(ge=0)
    stage: str = Field(pattern='^(lead|qualified|proposal|negotiation|won|lost)$')
    probability: int = Field(ge=0, le=100)
    expected_close: date = Field()
    notes: str | None = Field(default=None, max_length=5000)


class DealOut(DealIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime


class ActivityIn(BaseModel):
    kind: str = Field(pattern='^(call|meeting|email|task)$')
    note: str = Field(default='', max_length=500)


class ActivityOut(ActivityIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
    deal_id: int
    created_at: datetime
