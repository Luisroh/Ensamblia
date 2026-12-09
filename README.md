# 🎸 Ensamblia

> **La red social para músicos, grupos y locales.**
> Conecta, toca, crea. Encuentra tu banda, tu local, tu próximo escenario.

[![Web](https://img.shields.io/badge/🌐_Demo_en_vivo-ensamblia--frontend.onrender.com-FFDC36?style=for-the-badge&logo=render&logoColor=20251F)](https://ensamblia-frontend.onrender.com)
[![API](https://img.shields.io/badge/🔌_API-ensamblia.onrender.com-202E2D?style=for-the-badge&logo=django&logoColor=FFDC36)](https://ensamblia.onrender.com/api/docs/)
[![Tests Back](https://img.shields.io/badge/Back-330_tests-2D7258?style=for-the-badge&logo=pytest&logoColor=white)](#-tests)
[![Tests Front](https://img.shields.io/badge/Front-317_tests-42389A?style=for-the-badge&logo=vitest&logoColor=white)](#-tests)

---

## ✨ ¿Qué es Ensamblia?

**Ensamblia** es una plataforma que conecta a **músicos, grupos y locales** en un mismo espacio.
Perfiles, anuncios, chat en tiempo real, búsqueda de locales, match con motivos y calendario de eventos.

Nació como proyecto final del ciclo **IFCD0112 (POO y Bases de Datos Relacionales)** y ha crecido hasta convertirse en una aplicación **full-stack completa**, migrada desde Node.js/Express a **Django + DRF + Channels** con un **rediseño integral del frontend** en 2026.

> 🎨 El frontend sigue el design system del landing: **amarillo #FFDC36**, crema #FFFDF8, ink #20251F y tipografía **DM Mono + Inter**.

---

## 🚀 Demo

| Recurso | Enlace |
|---|---|
| 🌐 **App desplegada** | [ensamblia-frontend.onrender.com](https://ensamblia-frontend.onrender.com) |
| 🔌 **API + Swagger** | [ensamblia.onrender.com/api/docs/](https://ensamblia.onrender.com/api/docs/) |
| ⚙️ **Admin Django** | [ensamblia.onrender.com/admin/](https://ensamblia.onrender.com/admin/) |

> ⏳ El plan gratuito de Render duerme el servicio tras 15 min de inactividad. La primera visita puede tardar ~30-50s en despertar. UptimeRobot lo mantiene despierto con pings cada 5 min.

---

## 🎯 Qué hace

- **Perfiles** de tipo músico, grupo o local. Un local añade ciudad, dirección, aforo y tipo (ensayo, sala, bar, teatro…).
- **Anuncios** con comentarios y multimedia, y un bloque opcional **"¿Qué buscas?"** (tipo de perfil, instrumento, estilos).
- **Chat** en tiempo real con adjuntos y notificaciones.
- **Locales** (`/locales`): búsqueda por tipo (ensayar o tocar), ciudad, comarca, aforo y estilo, ordenada por afinidad.
- **Match** (`/match`): músicos, grupos, locales de ensayo, locales para tocar y anuncios que encajan contigo, con el motivo de cada sugerencia (cercanía, estilos en común, instrumento).
- **Eventos** (`/eventos`): calendario mensual de conciertos y actuaciones, con detalle y publicación.
- **Precios** (`/precios`): planes Free, Basic y Premium. Todavía sin pasarela de pago.

---

## 🧱 Stack

### Back

- Python 3.11+
- Django 5
- Django REST Framework
- PostgreSQL 17 (Docker)
- Redis 7 (Channels + cache de presencia)
- MinIO (S3-compatible) para archivos
- Daphne (ASGI, WebSockets)
- pytest + pytest-django + pytest-asyncio (330 tests)

### Front

- React 19
- Vite 8
- React Router 7
- CSS Modules (cero estilos inline)
- Vitest 5 + Testing Library + MSW 3 + mock-socket (317 tests)
- lucide-react (iconos)

---

## 🛠️ Puesta en marcha (desarrollo)

### Requisitos

- Python 3.11+
- Node 20+
- Docker Desktop

### 1. Levantar servicios (BD, Redis, MinIO)

Desde la carpeta `ensamblia DB/`:

```bash
docker compose up -d
```

Verifica:

```bash
docker ps
```

Debes ver:

- `ensamblia_db` (PostgreSQL, puerto 5434)
- `ensamblia_redis` (Redis, puerto 6379)
- `ensamblia_minio` (MinIO, puertos 9000 API / 9001 consola)
- `ensamblia_minio_init` (aplica la bucket policy y termina)

### 2. Back

Desde la raíz del repositorio:

```bash
python -m venv .venv
# Windows: .\.venv\Scripts\Activate.ps1
# Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
# Edita .env con tus credenciales (por defecto ya funciona con el compose)

python manage.py migrate
python manage.py seed_data
python manage.py createsuperuser

python manage.py runserver
```

- API: http://127.0.0.1:8000/api
- Swagger: http://127.0.0.1:8000/api/docs/
- Admin: http://127.0.0.1:8000/admin/

### 3. Front

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

- App: http://localhost:5173

### Después de cada `git pull`

Si han entrado migraciones nuevas (por ejemplo `locales`, `matching` o `eventos`), aplícalas antes de arrancar:

```bash
python manage.py migrate
```

Si no, las páginas nuevas devolverán error 500 porque faltarán sus tablas.

### Credenciales del seed

- `ana` / `ana123`
- `luis` / `luis123`
- `marta` / `marta123`

---

## 🧪 Tests

### Back

```bash
python -m pytest -q
```

La primera vez después de que entren modelos nuevos, crea de nuevo la BD de test (`pytest.ini` la reutiliza y no ve las tablas nuevas):

```bash
python -m pytest -q --create-db
```

**330 tests**. Cubren:

- Auth (registro, login, tokens, 401/403)
- Perfiles (CRUD, validaciones, N:M)
- Anuncios (CRUD, propiedad, paginación, filtros, búsqueda, ordenación)
- Comentarios (CRUD, propiedad)
- Chats (privacidad, no leídos, iniciar conversación)
- Mensajes (CRUD, privacidad, adjuntos)
- Mensajes leídos (privacidad)
- WebSockets (conexión, mensajes, typing, edición, borrado, adjuntos)
- Catálogo (permisos admin)
- Multimedia (CRUD, presigned URL, contrato storage híbrido)
- Locales (datos del local, búsqueda con filtros y afinidad, artistas sugeridos)
- Match (sugerencias por tipo, motivos, "¿Qué buscas?" de anuncios, anuncios para mí, candidatos)
- Eventos (crear, listar por fechas y filtros, editar y borrar solo el autor, no suplantar locales)

### Front

```bash
cd frontend
npm run test:run
npm run test
npm run test:coverage
```

Lint (no hay script `npm run lint`):

```bash
npx oxlint src
```

**317 tests**. Cubren:

- `api/axios` (extractList, parseApiError, interceptor 401, barra final)
- `AuthContext` (hidratación, login, logout, evento auth:unauthorized)
- Router (guards, layouts)
- Navbars (landing + app, condicionales a sesión, badge)
- `ui/` (Button, IconButton, Input, Textarea, Select, Field, Card, Tag, Badge, Avatar, SectionLabel, PageHeader, EmptyState, Modal, Lightbox, Spinner)
- Páginas (Login, Register, 404, Anuncios, Detalle, Crear, Perfil público)
- Chat (ChatBox, ConversationItem, ChatHeader, MensajeBubble, MessageInput, DeleteMessageModal, AdjuntoPreview)
- Multimedia (MultimediaPreview, FileUploader, MediaGallery, EditarMediosModal)
- Anuncios (AnuncioCard, MisAnuncios, Comentarios, FiltrosAnuncios, "¿Qué buscas?")
- Locales, Match, Eventos (calendario, crear, detalle) y Precios

---

## 🗄️ Contrato MinIO híbrido

Los archivos viven en MinIO (S3-compatible) bajo dos prefijos con políticas distintas:

| Prefijo | Visibilidad | URL | Quién |
|---|---|---|---|
| `multimedia/*` | Público | http://127.0.0.1:9000/ensamblia-media/multimedia/... (estable, sin firma) | Biblioteca de medios del perfil, anuncios, avatares |
| `chat/*` | Privado | .../chat/...?X-Amz-Signature=... (firmada, 300s) | Adjuntos efímeros del chat |

Implementación:

- Bucket policy selectiva (`minio-policy.json`): permite `s3:GetObject` anónimo solo en `multimedia/*`.
- Dos storages en Django (`base.py`): `default` (firmado, chat) y `public_media` (sin firma, `default_acl='public-read'`).
- `Multimedia.archivo` usa `storage=public_media`.
- `MensajeAdjunto.archivo` usa `default`.
- `presigned_url` de multimedia añade `ACL='public-read'` al `PUT`; el front envía `x-amz-acl: public-read` en la subida.

Tests de contrato:

- multimedia: URL sin `X-Amz-Signature`.
- chat: URL con `X-Amz-Signature`.

---

## 🎨 Design system

El front usa CSS Modules en todas partes (cero estilos inline) y un design system en `src/components/ui/`.

- Tokens en `src/index.css` (paleta landing + DM Mono + Inter).
- Componentes en `src/components/ui/`: Button, IconButton, Spinner, Field, Input, Textarea, Select, Card, Tag, Badge, Avatar, SectionLabel, PageHeader, EmptyState, Modal, Lightbox.
- Hooks en `src/hooks/`: useBodyLock, useFocusTrap.
- Alias `@/` -> `src/` (configurado en `vite.config.js` y `jsconfig.json`).

El landing (`/`) mantiene su propio `landing.css` (diseño original), y el resto de la app usa el design system.

---

## 🆕 Endpoints añadidos en octubre de 2026

La documentación completa está en Swagger (`/api/docs/`).

| Método y ruta | Acceso | Para qué |
|---|---|---|
| `GET /api/locales/` | Público | Buscar locales (ciudad, comarca, aforo, tipo, estilo, texto). Con sesión, ordena por afinidad |
| `GET / PUT /api/locales/<id>/` | Público / dueño | Datos de un local |
| `GET /api/locales/<id>/artistas-sugeridos/` | Público | Músicos y grupos que encajan con un local |
| `GET /api/match/?busco=musico\|grupo\|ensayo\|tocar\|anuncios` | Con sesión | Sugerencias con sus motivos |
| `GET / PUT /api/match/anuncios/<id>/busqueda/` | Público / autor | "¿Qué buscas?" de un anuncio (si no lo tiene, se deduce del texto) |
| `GET /api/match/anuncios/<id>/candidatos/` | Autor | Perfiles que encajan con su anuncio |
| `GET / POST /api/eventos/` | Público / con sesión | Listar eventos (desde, hasta, ciudad, comarca, género, perfil) y publicar |
| `GET / PUT / DELETE /api/eventos/<id>/` | Público / autor | Detalle, editar y borrar |
| `GET /api/eventos/mis-perfiles/` | Con sesión | Perfiles con los que puedo publicar |

---

## 🔌 WebSockets

- **Chat**: `ws://localhost:8000/ws/chat/<chat_id>/?token=<JWT>`
  - Entrantes: `mensaje`, `typing`, `leido`, `editar_mensaje`, `borrar_mensaje`.
  - Salientes: `mensaje`, `typing`, `leido`, `status`, `presence_snapshot`, `mensaje_editado`, `mensaje_borrado`.
- **Notificaciones globales**: `ws://localhost:8000/ws/notifications/?token=<JWT>`
  - Salientes: `nuevo_mensaje`.

Token: JWT en query string (`?token=`), validado por `JwtAuthMiddleware`.

Reconexión: el front reintenta cada 2s si el WS se cae.

---

## 📁 Estructura

```
Proyecto final - Ensamblia/
├── .env.example
├── manage.py
├── pytest.ini
├── requirements.txt
├── README.md
├── MIGRATION_NOTES.md
├── minio-policy.json
├── config/
│   ├── settings/
│   │   ├── base.py
│   │   ├── development.py
│   │   └── production.py
│   ├── asgi.py
│   ├── urls.py
│   └── wsgi.py
├── apps/
│   ├── usuarios/
│   ├── catalogo/
│   ├── perfiles/
│   ├── anuncios/
│   ├── chats/
│   ├── multimedia/
│   ├── locales/
│   ├── matching/
│   └── eventos/
├── ensamblia DB/
│   ├── docker-compose.yml
│   └── .env
└── frontend/
    ├── src/
    │   ├── api/
    │   ├── components/
    │   ├── context/
    │   ├── hooks/
    │   ├── pages/
    │   ├── router/
    │   ├── test/
    │   ├── utils/
    │   ├── App.jsx
    │   ├── index.css
    │   └── main.jsx
    ├── vite.config.js
    ├── jsconfig.json
    └── README.md
```

---

## ⚠️ Problemas conocidos

Ninguno bloqueante.

Cosas a vigilar:

- URLs firmadas de `chat/*` caducan a los 300s. Si un usuario deja el chat abierto mucho tiempo, los adjuntos antiguos que se cargan al hacer scroll tendrán URLs caducadas. Pendiente: `onError` en AdjuntoPreview que re-firme.
- Vídeos del chat: se muestran con controles nativos, sin lightbox. Los de multimedia (anuncios/perfil) sí se amplían. Decisión consciente.
- WS de notificaciones en StrictMode: resuelto en G.3 (creación diferida del socket).
- BDs locales creadas con el SQL antiguo de Node: a las tablas pivote les falta la columna `id` y algunos endpoints dan 500. Hay que recrear la BD con `migrate`.

---

---

## 📄 Licencia y derechos de autor

© 2026 **Ensamblia** — Proyecto final del ciclo **IFCD0112 (POO y Bases de Datos Relacionales)**.

Todos los derechos reservados.

Este proyecto ha sido desarrollado con fines académicos por el equipo de Ensamblia:

- **Maite**
- **Marga**
- **Raquel**
- **Luis**

Queda prohibida la reproducción, distribución o uso comercial total o parcial de este software sin autorización expresa de los autores.

Las librerías de terceros utilizadas (Django, React, Vite, etc.) mantienen sus propias licencias originales.

---

<p align="center">
  <strong>🎶 Hecho para quienes no pueden dejar de escuchar.</strong>
</p>
