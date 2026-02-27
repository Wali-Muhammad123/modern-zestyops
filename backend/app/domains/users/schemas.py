import uuid
from typing import Optional

from pydantic import EmailStr
from sqlmodel import Field, SQLModel

from .models import UserBase


class RolePublic(SQLModel):
    id: int
    role_name: str


class UserPublic(UserBase):
    id: uuid.UUID
    # NEW: This includes the role object in your API output
    role_data: Optional[RolePublic] = None


class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=128)
    # NEW: Allow assigning a role during creation
    role_id: Optional[int] = None


class UserUpdate(SQLModel):  # Inheriting from SQLModel directly avoids the # type: ignore issue
    email: Optional[EmailStr] = Field(default=None, max_length=255)
    full_name: Optional[str] = Field(default=None, max_length=255)
    password: Optional[str] = Field(default=None, min_length=8, max_length=128)
    role_id: Optional[int] = None
