from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from src.comments.models import Comment
from src.comments.schemas import CommentResponse, CommentCreate, CommentUpdate
from sqlalchemy.ext.asyncio import AsyncSession
from src.databese import get_async_session


router = APIRouter(
    prefix="/comments",
    tags=["Comments"]
)


@router.get("/", response_model=Optional[List[CommentResponse]])
async def get_comment(session: AsyncSession = Depends(get_async_session)):
    query = select(Comment)
    query_result = await session.scalars(query)
    result = query_result.all()
    return result
#after this import in main.py(from src.users.routers import router as users_router)
# and app.include_router(users_router)
@router.post("/", response_model=CommentResponse, status_code=201)
async def create_comment(payload: CommentCreate, session: AsyncSession = Depends(get_async_session)):
    new_comment = Comment(
        content=payload.content.model_dump(),
        user_id=payload.user_id,
        event_id=payload.event_id

    )
    session.add(new_comment)
    await session.commit()
    return new_comment

#How to get, modify and delete USER
@router.get("/{comment_id}", response_model=CommentResponse)
async def get_comment(comment_id: int, session: AsyncSession = Depends(get_async_session)):
    query = select(Comment).where(Comment.id == comment_id)
    query_result = await session.scalars(query)
    result = query_result.first()
    if result is None:
        raise HTTPException(status_code=404, detail="Comment not found")
    return result

#modify user and go to schemas.py
##to modify user keeping all models created adding new class

@router.patch("/{comment_id}", response_model=CommentResponse)
async def update_comment(comment_id: int, comment: CommentUpdate, session: AsyncSession = Depends(get_async_session)):
    query = select(Comment).where(Comment.id == comment_id)
    query_result = await session.scalars(query)
    result = query_result.first()
    if result is None:
        raise HTTPException(status_code=404, detail="Comment not found")

    for field, value in comment.model_dump().items():
        if value is not None:
            setattr(result, field, value.model_dump() if hasattr(value, "model_dump") else value)

    await session.commit()
    return result

#HOW TO DELETE Comment

@router.delete("/{comment_id}", status_code=204)
async def delete_comment(comment_id: int, session: AsyncSession = Depends(get_async_session)):
    query = select(Comment).where(Comment.id == comment_id)
    query_result = await session.scalars(query)
    result = query_result.first()
    if result is None:
        raise HTTPException(status_code=404, detail="Comment not found")

    await session.delete(result)
    await session.commit()
    return None