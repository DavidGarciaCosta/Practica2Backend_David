from pydantic import BaseModel, ConfigDict, Field, field_validator


class ProductBase(BaseModel):
    nombre: str = Field(min_length=3, max_length=120)
    categoria: str = Field(default="General", min_length=2, max_length=120)
    precio: float = Field(gt=0)
    activo: bool = True

    @field_validator("nombre", "categoria", mode="before")
    @classmethod
    def normalize_text(cls, value):
        if value is None:
            return value
        return str(value).strip()


class ProductCreate(ProductBase):
    imagen: str | None = None


class ProductUpdate(BaseModel):
    nombre: str | None = Field(default=None, min_length=3, max_length=120)
    categoria: str | None = Field(default=None, min_length=2, max_length=120)
    precio: float | None = Field(default=None, gt=0)
    activo: bool | None = None

    @field_validator("nombre", "categoria", mode="before")
    @classmethod
    def normalize_optional_text(cls, value):
        if value is None:
            return value
        return str(value).strip()


class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    id: int
    nombre: str
    categoria: str
    precio: float
    imagen: str | None = None
    activo: bool

    @property
    def _id(self) -> str:
        return str(self.id)

    def model_dump(self, *args, **kwargs):
        data = super().model_dump(*args, **kwargs)
        data["_id"] = str(data.pop("id"))
        return data
