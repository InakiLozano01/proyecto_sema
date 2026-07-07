from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

from app.core.config import obtener_configuracion
from app.db import cerrar_conexiones, verificar_conexion

configuracion = obtener_configuracion()


@asynccontextmanager
async def ciclo_de_vida(app: FastAPI):
    yield
    await cerrar_conexiones()


app = FastAPI(
    title=configuracion.nombre_app,
    version="0.1.0",
    description="API mínima de Proyecto SEMA con conexión a PostgreSQL.",
    lifespan=ciclo_de_vida,
)


@app.get("/", tags=["base"])
async def raiz():
    return {
        "mensaje": "Proyecto SEMA API está lista.",
        "ambiente": configuracion.ambiente,
    }


@app.get("/salud", tags=["salud"])
async def salud():
    return {
        "estado": "ok",
        "servicio": configuracion.nombre_app,
    }


@app.get("/salud/db", tags=["salud"])
async def salud_base_de_datos():
    try:
        await verificar_conexion()
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="No se pudo conectar con PostgreSQL.",
        ) from exc

    return {
        "estado": "ok",
        "base_de_datos": "conectada",
    }

