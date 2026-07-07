# Proyecto SEMA - Instrucciones para agentes

Este es un proyecto en español. Escribí documentación, comentarios,
mensajes de API, nombres de dominio y textos visibles en español, salvo
cuando una herramienta o biblioteca exija inglés.

## Contexto técnico

- API en Python con FastAPI.
- Base de datos PostgreSQL.
- Ejecución y verificación mediante Docker Compose.
- Este directorio representa el entorno de desarrollo.

## Reglas operativas

- Seguí primero las reglas canónicas de `/home/ubuntu/vps/AGENTS.md`.
- No ejecutes `python`, `pip`, `pytest`, `uvicorn` ni procesos similares
  directamente en el host. Todo debe correr dentro de contenedores con límites.
- Mantené `docker-compose.yml` con `cpus`, `mem_limit`, `memswap_limit`,
  `pids_limit` y `deploy.resources.limits`.
- Todo puerto publicado debe estar ligado a `127.0.0.1`.
- No publiques PostgreSQL al host si solo lo usa la API.
- No confirmes `.env`; actualizá `.env.example` cuando cambien variables.
- Si cambiás estructura compartida de la app, replicá el cambio en `../prod`
  salvo que el usuario pida trabajar solo en un entorno.

