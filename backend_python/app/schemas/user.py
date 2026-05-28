from pydantic import BaseModel, ConfigDict, Field, field_validator


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=80)
    password: str = Field(min_length=4, max_length=120)
    role: str = "user"

    @field_validator("username", mode="before")
    @classmethod
    def normalize_username(cls, value):
        return str(value or "").strip()

    @field_validator("role")
    @classmethod
    def validate_role(cls, value):
        return "admin" if value == "admin" else "user"


class UserUpdate(BaseModel):
    username: str = Field(min_length=3, max_length=80)
    role: str = "user"
    password: str | None = Field(default=None, max_length=120)

    @field_validator("username", mode="before")
    @classmethod
    def normalize_username(cls, value):
        return str(value or "").strip()

    @field_validator("password")
    @classmethod
    def validate_password(cls, value):
        if value is not None and value != "" and len(value) < 4:
            raise ValueError("La contrasena debe tener al menos 4 caracteres.")
        return value

    @field_validator("role")
    @classmethod
    def validate_role(cls, value):
        return "admin" if value == "admin" else "user"


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    role: str

    def model_dump(self, *args, **kwargs):
        data = super().model_dump(*args, **kwargs)
        data["_id"] = str(data.pop("id"))
        return data
