from src.schemas import CustomBase
from typing import Optional
from datetime import datetime
from pydantic import PositiveInt, Field


class ContentSchema(CustomBase):
    title: str = Field(..., examples=["Titolo"])
    text: str = Field(..., examples=["Contenuto del commento"])
    raiting: int = Field(..., ge=1, le=10, examples=[5])


#how to create user and create it inside router with decorator

class CommentResponse(CustomBase):
    id: PositiveInt
    content: ContentSchema
    user_id: PositiveInt = Field(..., examples=[1])
    event_id: PositiveInt = Field(..., examples=[1])
    created_id: datetime


class CommentCreate(CustomBase):
    content: ContentSchema
    user_id: PositiveInt = Field(..., examples=[1])
    event_id: PositiveInt = Field(..., examples=[1])


#to modify user keeping all models create and import optional
class CommentUpdate(CustomBase):
    content: Optional[ContentSchema] = None
    user_id: Optional[int] = Field(None, examples=[1])
    event_id: Optional[int] = Field(None, examples=[1])