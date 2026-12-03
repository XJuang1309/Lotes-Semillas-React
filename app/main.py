from fastapi import FastAPI, HTTPException

from .db import conectar
from .schemas import Lote, LoteNuevo

app= FastAPI (title= "API de Lotes")

@app.get ("/api/lotes", response_model = list[Lote])
def listar_lotes ():
    with conectar () as conexion , conexion.cursor() as cursor:
        cursor.execute ("SELECT id, area_m2, nombre_cultivo, descripcion_lote FROM lotes ORDER BY id")
        return cursor.fetchall()

        @app.post ("/api/lotes", response_model = Lote , status_code=201)
        def crear_lote (datos= LoteNuevo):
            nombre_cultivo= datos.nombre_cultivo.strip()
            if not nombre_cultivo:
                raise HTTPException (422, "Escribe un nombre valido")
                with conectar () as conexion, conexion.cursor() as cursor:
                    cursor execute ("INSERT INTO lotes (nombre_cultivo) VALUES (%s)", (nombre_cultivo,))
                    lote= Lote (id= cursor.lastrowid , nombre_cultivo= nombre_cultivo)
                    conexion.commit()
                    return lote


                @app delete ("/api/lotes/{id}", status_code=204)
                def eliminar_lote (id, int);
                with conectar() as conexion, conexion.cursor() as cursor:
                    cursor.execute ("DELETE FROM lotes WHERE id= %s" ,(id))
                    if cursor.rowcount =0:
                        raise HTTPException (404, "Lote no encontrado")
                        conexion.commit()
                        return Response (status_code= 204)