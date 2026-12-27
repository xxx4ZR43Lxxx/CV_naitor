# Cazaempleo

Asistente local para encontrar pocas vacantes con alto encaje, preparar materiales y dejar la decisión final en manos de cada persona. El sistema no envía postulaciones ni automatiza cuentas de redes sociales.

La primera base usa Django, PostgreSQL y Django-Q2 con la base de datos como cola. La web y el worker corren en Docker; la web solo se publica en `127.0.0.1:8000`.

## Estado

La base incluye la aplicación Django, el usuario personalizable, PostgreSQL, una tarea de worker que se puede lanzar desde Inicio y recolectores iniciales para Greenhouse, Lever, Ashby y Hacker News. La recolección se lanza manualmente desde Administración; el horario diario y el Top 5 quedan para las siguientes iteraciones.

Greenhouse, Lever y Ashby ofrecen vacantes publicadas por tablero de empresa; no son buscadores globales. Para esas tres fuentes, agrega en Administración el identificador público del tablero de cada empresa. Hacker News es la fuente general inicial y se consulta por su API pública, incluidos empleos directos y una cantidad limitada de comentarios del hilo más reciente “Who is hiring?”.

No se elige perfil ni proveedor de IA por defecto. El perfil configurable se añadirá en la fase núcleo; cada usuario podrá dejar la IA apagada.

## Requisitos

- Docker Desktop o Docker Engine con Docker Compose.
- Una clave Django local y una contraseña local para PostgreSQL.
- No se necesitan claves de servicios externos para arrancar esta fase.

## Instalación

```sh
cp .env.example .env
```

Edita `.env` y reemplaza `DJANGO_SECRET_KEY` y `POSTGRES_PASSWORD`. Puedes generar la clave Django así:

```sh
python3 -c "import secrets; print(secrets.token_urlsafe(48))"
```

Arranca los servicios:

```sh
docker compose up -d --build
```

Abre [http://localhost:8000](http://localhost:8000). La base no publica un puerto en el host. Para apagar los servicios conserva los datos con `docker compose down`; para borrar también los datos usa `docker compose down -v`.

## Usuario administrador

```sh
docker compose exec web python manage.py createsuperuser
```

El panel de administración queda en [http://localhost:8000/admin/](http://localhost:8000/admin/). La migración inicial crea una fuente de Hacker News. Para agregar un tablero de empresa, crea una fuente con su plataforma, nombre e identificador público. Selecciona una o más fuentes y usa la acción **Encolar recolección de fuentes seleccionadas**.

## Tarea de prueba del worker

En Inicio, pulsa **Ejecutar tarea de prueba**. La tarea se encola en PostgreSQL y el worker cambia su estado a completada. El mismo flujo servirá de base para la recolección programada.

## Configuración de IA

La instalación inicia con `LLM_PROVIDER=none`. Más adelante puedes configurar `gemini` con `GEMINI_API_KEY` y `GEMINI_MODEL`, o `ollama` con `OLLAMA_BASE_URL` y `OLLAMA_MODEL`. Las claves se guardan solo en `.env`, que Git y Docker excluyen.

## Datos locales

Las cargas futuras de CV, los documentos generados y la base de datos viven en volúmenes locales de Docker. No agregues CV, contactos, `.env` ni datos reales al repositorio. Los ejemplos y pruebas de CI deben usar datos ficticios.

## Desarrollo

La imagen usa Python 3.13, Django 5.2 LTS y PostgreSQL 18, según el plan. Las dependencias de desarrollo incluyen pytest, pytest-django y Ruff. Para ejecutar Ruff dentro del contenedor de desarrollo:

```sh
docker compose run --rm --build web ruff check .
```

La interfaz de esta fase usa CSS local. Pico CSS quedó archivado y su versión 2.1.1 es final, así que no se carga una hoja externa en cada navegador. Si se incorporan interacciones HTMX, el recurso se debe servir localmente.

## Fuentes revisadas para el arranque

- Greenhouse Job Board API: [documentación oficial](https://docs.greenhouse.io/job-board). Las lecturas públicas usan el token del tablero; la API de aplicación no forma parte del proyecto.
- Lever Postings API: [documentación oficial](https://github.com/lever/postings-api). Se usarán lecturas de vacantes publicadas; no se llamará al endpoint de postulación.
- Ashby Job Postings API: [documentación oficial](https://developers.ashbyhq.com/docs/public-job-posting-api). Se limitará a vacantes públicas y listadas.
- Hacker News API: [documentación oficial](https://github.com/HackerNews/API). Se consultarán los hilos y comentarios públicos de empleo con una frecuencia conservadora.

## Licencia

MIT. Consulta `LICENSE`.
