# Proyecto SEMA - Desarrollo

API mínima en FastAPI con PostgreSQL. Todo el contenido operativo está escrito
en español y el proyecto se ejecuta con Docker Compose.

## Estructura

```text
app/
  core/config.py      # Configuración desde variables de entorno
  db.py               # Motor async de PostgreSQL y prueba de conexión
  main.py             # Aplicación FastAPI y endpoints de salud
docker-compose.yml    # Entorno de desarrollo con API + PostgreSQL
Dockerfile            # Imagen de la API
.env.example          # Plantilla de variables
.env                  # Variables reales locales, ignoradas por git
```

## Variables

El archivo `.env` ya quedó creado con valores reales de desarrollo. Para
preparar otro entorno:

```bash
cp .env.example .env
```

Luego ajustá como mínimo:

- `POSTGRES_PASSWORD`
- `DATABASE_URL`
- `HOST_API_PORT`

## Despliegue de desarrollo

Desde este directorio:

```bash
uptime
docker stats --no-stream
free -h
docker compose config --quiet
docker compose up -d --build
```

La API queda disponible en:

```text
http://127.0.0.1:8010
http://127.0.0.1:8010/salud
http://127.0.0.1:8010/salud/db
```

Para ver logs:

```bash
docker compose logs -f api
```

Para abrir PostgreSQL desde el contenedor:

```bash
docker compose exec db sh -lc 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
```

Para apagar el entorno:

```bash
docker compose down
```

Para borrar también el volumen de base de datos de desarrollo:

```bash
docker compose down -v
```

## Notas para agentes

- No ejecutes Python, pip, pytest ni uvicorn en el host.
- Usá siempre Docker Compose para construir, levantar y verificar.
- Antes de construir o levantar contenedores en el VPS, revisá carga, memoria y
  consumo de Docker.
- PostgreSQL no publica puerto al host; la API lo alcanza por DNS interno
  como `db:5432`.
- Si agregás variables nuevas, actualizá `.env.example` y documentalas acá.
