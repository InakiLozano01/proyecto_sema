# Proyecto SEMA - Producción

API mínima en FastAPI con PostgreSQL. Todo el contenido operativo está escrito
en español y el proyecto se ejecuta con Docker Compose.

## Estructura

```text
app/
  core/config.py      # Configuración desde variables de entorno
  db.py               # Motor async de PostgreSQL y prueba de conexión
  main.py             # Aplicación FastAPI y endpoints de salud
docker-compose.yml    # Entorno de producción con API + PostgreSQL
Dockerfile            # Imagen de la API
.env.example          # Plantilla de variables
.env                  # Variables reales locales, ignoradas por git
```

## Variables

El archivo `.env` ya quedó creado con valores reales iniciales de producción.
Antes de exponer el servicio públicamente, reemplazá como mínimo:

- `POSTGRES_PASSWORD`
- `DATABASE_URL`
- `HOST_API_PORT` si el puerto entra en conflicto con otro servicio

## Despliegue de producción

Desde este directorio:

```bash
uptime
docker stats --no-stream
free -h
docker compose config --quiet
docker compose up -d --build
```

La API queda disponible en loopback para nginx en:

```text
http://127.0.0.1:8020
http://127.0.0.1:8020/salud
http://127.0.0.1:8020/salud/db
```

Para publicarla con nginx, agregá un vhost en `/home/ubuntu/vps/nginx/nginx.conf`
que apunte a:

```nginx
proxy_pass http://127.0.0.1:8020;
```

Luego validá y recargá nginx:

```bash
docker exec nginx-nginx-1 nginx -t
docker exec nginx-nginx-1 nginx -s reload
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

## Notas para agentes

- No ejecutes Python, pip, pytest ni uvicorn en el host.
- Usá siempre Docker Compose para construir, levantar y verificar.
- Antes de construir o levantar contenedores en el VPS, revisá carga, memoria y
  consumo de Docker.
- PostgreSQL no publica puerto al host; la API lo alcanza por DNS interno
  como `db:5432`.
- Si agregás variables nuevas, actualizá `.env.example` y documentalas acá.
