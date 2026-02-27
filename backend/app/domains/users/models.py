import uuid
from typing import List, Optional

from pydantic import EmailStr
from sqlmodel import Field, Relationship, SQLModel


class UserBase(SQLModel):
    email: EmailStr = Field(unique=True, index=True, max_length=255)
    full_name: Optional[str] = Field(default=None, max_length=255)
    is_active: bool = True
    is_superuser: bool = False


class UserRoles(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    role_name: str = Field(unique=True)

    # Allows role.users access
    users: List["UserModel"] = Relationship(back_populates="role_data")


class UserModel(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str

    # NEW: The link to the role
    role_id: Optional[int] = Field(default=None, foreign_key="userroles.id")

    # NEW: Relationship for ORM access
    role_data: Optional[UserRoles] = Relationship(back_populates="users")