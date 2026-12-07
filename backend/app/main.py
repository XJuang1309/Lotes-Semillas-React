from fastapi import FastAPI, HTTPException, Response

from .db import conectar
from .schemas import Lote, LoteNuevo


app = FastAPI(title="API de Lotes")


@app.get("/api/lotes", response_model=list[Lote])
def listar_lotes():
    with conectar() as conexion, conexion.cursor() as cursor:
        cursor.execute("SELECT id, nombre_cultivo, area_m2, descripcion_lote, cantidad_semillas FROM lotes ORDER BY id")
        return cursor.fetchall()


@app.post("/api/lotes", response_model=Lote, status_code=201)
def crear_lote(datos: LoteNuevo):
    nombre_cultivo = datos.nombre_cultivo.strip()

    if not nombre_cultivo:
        raise HTTPException(422, "Escribe un nombre válido")

    with conectar() as conexion, conexion.cursor() as cursor:
        cursor.execute(
            "INSERT INTO lotes (nombre_cultivo, area_m2, descripcion_lote, cantidad_semillas) VALUES (%s, %s, %s, %s)",
            (nombre_cultivo, datos.area_m2, datos.descripcion_lote, datos.cantidad_semillas),
        )

        lote = Lote(id=cursor.lastrowid,nombre_cultivo=nombre_cultivo,area_m2=datos.area_m2,descripcion_lote=datos.descripcion_lote,cantidad_semillas=datos.cantidad_semillas,)

        conexion.commit()
        return lote


@app.delete("/api/lotes/{lote_id}", status_code=204)
def eliminar_lote(lote_id: int):
    with conectar() as conexion, conexion.cursor() as cursor:
        cursor.execute("DELETE FROM lotes WHERE id = %s", (lote_id,))

        if cursor.rowcount == 0:
            raise HTTPException(404, "Lote no encontrado")

        conexion.commit()

    return Response(status_code=204)
