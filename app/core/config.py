from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Configuracion(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    nombre_app: str = Field(default="Proyecto SEMA", alias="APP_NAME")
    ambiente: str = Field(default="desarrollo", alias="APP_ENV")
    database_url: str = Field(alias="DATABASE_URL")


@lru_cache
def obtener_configuracion() -> Configuracion:
    return Configuracion()

