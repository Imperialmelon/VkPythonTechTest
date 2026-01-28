from pydantic import BaseModel
from pydantic import EmailStr, Field
from datetime import datetime
from enum import StrEnum


class UserEnv(StrEnum):
    PROD = "prod"
    PREPROD = "preprod"
    STAGE = "stage"


class UserDomain(StrEnum):
    CANARY = "canary"
    REGULAR = "regular"


class LoginRequest(BaseModel):
    login: EmailStr
    password: str


class CreateRequest(BaseModel):
    login: EmailStr
    password: str
    project_id: int
    env: UserEnv
    domain: UserDomain


class UserToCreate(BaseModel):
    login: EmailStr
    hashed_password: str
    salt: str
    project_id: int
    env: UserEnv
    domain: UserDomain


class UserResponse(BaseModel):
    id: int
    login: EmailStr
    project_id: int
    env: UserEnv
    domain: UserDomain
    created_at: datetime
    locktime: datetime | None

    class Config:
        from_attributes = True


class UserWithHash(BaseModel):
    id: int
    login: EmailStr
    hashed_password: str
    salt: str


class UserList(BaseModel):
    users: list[UserResponse]
