from sqlalchemy import text
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from app.core.config import obtener_configuracion

configuracion = obtener_configuracion()

engine = create_async_engine(
    configuracion.database_url,
    pool_pre_ping=True,
)

SesionAsync = async_sessionmaker(engine, expire_on_commit=False)


async def verificar_conexion() -> bool:
    async with engine.connect() as conexion:
        resultado = await conexion.execute(text("select 1"))
        return resultado.scalar_one() == 1


async def cerrar_conexiones() -> None:
    await engine.dispose()

