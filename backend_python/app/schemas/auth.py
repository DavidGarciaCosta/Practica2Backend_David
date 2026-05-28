from pydantic import BaseModel, Field, field_validator


class LoginRequest(BaseModel):
    username: str = Field(min_length=1)
    password: str = Field(min_length=1)

    @field_validator("username", "password", mode="before")
    @classmethod
    def normalize_text(cls, value):
        return str(value or "").strip()


class RegisterRequest(BaseModel):
    username: str = Field(min_length=3)
    password: str = Field(min_length=4)

    @field_validator("username", "password", mode="before")
    @classmethod
    def normalize_text(cls, value):
        return str(value or "").strip()


class TokenResponse(BaseModel):
    token: str
