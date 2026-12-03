from pydantic import BaseModel, Field

class LoteNuevo (BaseModel):
    nombre_cultivo=str =Field (min_length = 1, max_length = 80)

    class Lote (LoteNuevo):
        id: int

        class Lote (LoteNuevo):
            descripcion_lote= str =Field (min_length = 1, max_length = 100)

            class Lote (LoteNuevo):
                area_m2: int

                class Lote (LoteNuevo):
                    cantidad_semillas: int