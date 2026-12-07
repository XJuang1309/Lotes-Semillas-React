from pydantic import BaseModel, Field


class LoteNuevo(BaseModel):
    nombre_cultivo: str = Field(min_length=1, max_length=80)
    area_m2: int
    descripcion_lote: str = Field(min_length=1, max_length=100)
    cantidad_semillas: int = Field(gt=0)


class Lote(LoteNuevo):
    id: int