# Despliegue en HomeDroid Deployments (sin Docker)

Esta guía utiliza la función **Deployments** de HomeDroid. No requiere ni utiliza Docker, Docker Compose, imágenes OCI o Dockerfile. Prompt Studio se ejecuta como dos deployments independientes desde el mismo repositorio:

1. **Prompt Studio API**: Python + FastAPI + SQLite.
2. **Prompt Studio Web**: sitio estático generado por Vite y servido por el runtime estático de HomeDroid.

La separación permite que cada deployment tenga su propio runtime, puerto y variables de entorno. No configures el frontend como una URL `localhost`: el navegador del cliente debe alcanzar la API mediante la IP LAN del HomeDroid.

## Requisitos previos

- HomeDroid con el servidor iniciado y la función Deployments habilitada.
- HomeDroid y los dispositivos cliente en la misma LAN.
- Repositorio accesible por HTTPS: `https://github.com/pru3bad0s-creator/Prompt.git`.
- Puertos TCP 3003 y 3004 disponibles en el selector de Deployments.
- El servidor debe tener conectividad para descargar dependencias npm y Python durante el build.

Los puertos 3003/3004 son una propuesta para esta instalación. Si HomeDroid indica que alguno está ocupado, elige otro puerto libre y actualiza las variables relacionadas.

## Deployment 1: API

En HomeDroid → Deployments → New deployment:

| Campo | Valor |
|---|---|
| Name | `Prompt Studio API` |
| Source | Git |
| Repository | `https://github.com/pru3bad0s-creator/Prompt.git` |
| Branch | `main` |
| Runtime | `Python` |
| Port | `3004` |
| Build command | `cd backend && python -m venv .venv && .venv/bin/pip install -r requirements.txt` |
| Start command | `cd backend && mkdir -p /var/lib/prompt-studio && export DATABASE_URL=sqlite:////var/lib/prompt-studio/prompt_studio.db && exec .venv/bin/uvicorn app.main:app --host 0.0.0.0 --port "$PORT"` |

Variables de entorno del deployment API:

| Variable | Valor |
|---|---|
| `CORS_ORIGINS` | `http://192.168.100.40:3003` |
| `AI_BASE_URL` | Opcional; URL base compatible con OpenAI |
| `AI_API_KEY` | Opcional; secreto del proveedor de IA |
| `AI_MODEL` | Opcional; identificador del modelo |

El comando de inicio crea la carpeta de datos y fija una base SQLite fuera del directorio del repositorio, para que los builds posteriores no la borren al reemplazar el código. No establezcas `DATABASE_URL` en el formulario si mantienes el comando anterior, porque el comando ya define la ruta persistente.

## Deployment 2: frontend

Crear un segundo deployment con el mismo repositorio:

| Campo | Valor |
|---|---|
| Name | `Prompt Studio Web` |
| Source | Git |
| Repository | `https://github.com/pru3bad0s-creator/Prompt.git` |
| Branch | `main` |
| Runtime | `Static` |
| Port | `3003` |
| Build command | `apk add --no-cache nodejs npm && cd frontend && npm install && npm run build && cd .. && rm -rf dist && cp -R frontend/dist dist` |
| Start command | Dejar vacío; el runtime Static de HomeDroid sirve el directorio `dist`. |

Variable de entorno del deployment Web:

| Variable | Valor |
|---|---|
| `VITE_API_URL` | `http://192.168.100.40:3004` |

`VITE_API_URL` debe estar configurada antes de ejecutar el build porque Vite la incorpora al bundle estático. Si cambias la IP o el puerto de la API, actualiza esta variable y vuelve a desplegar el frontend.

## Orden de despliegue

1. Crear y desplegar **Prompt Studio API**.
2. Esperar a que el deployment API figure como activo.
3. Comprobar desde un navegador de la LAN: `http://192.168.100.40:3004/health`. Debe responder JSON con `"status":"ok"`.
4. Crear y desplegar **Prompt Studio Web** con `VITE_API_URL` apuntando a la API.
5. Abrir `http://192.168.100.40:3003/`.
6. Probar guardar un prompt, importar un TXT/JSON y revisar que el hilo aparezca después de recargar la página.
7. Si se configura proveedor IA, probar la generación con un hilo seleccionado.

## Qué significa el error anterior

`192.168.100.40` es una dirección privada. La URL `http://192.168.100.40:3003/` solo será accesible desde equipos que tengan ruta a esa LAN (por ejemplo, conectados al mismo Wi-Fi). No es una dirección pública de Internet. Para acceso remoto, utiliza una VPN privada como Tailscale o un túnel HTTPS seguro; no abras directamente la API sin autenticación.

## Diagnóstico

- Web no abre: confirma que el deployment Web esté activo y que el puerto 3003 esté asignado al deployment.
- Web abre pero muestra error de API: comprueba `VITE_API_URL`, el puerto 3004 y `CORS_ORIGINS`; luego vuelve a desplegar Web si cambiaste `VITE_API_URL`.
- API no inicia: revisa los logs de build/start, el runtime Python y que `/var/lib/prompt-studio` sea escribible.
- No se conservan datos: confirma que `DATABASE_URL` apunte a `/var/lib/prompt-studio/prompt_studio.db` y que esa ruta permanezca persistente en la instalación.
- La generación IA no funciona: confirma `AI_BASE_URL`, `AI_API_KEY` y `AI_MODEL` en el deployment API. La biblioteca e importación funcionan sin proveedor IA.

## Seguridad y limitaciones

- La versión actual no incluye autenticación multiusuario ni aislamiento por usuario. Mantén ambos deployments restringidos a una LAN confiable o VPN privada.
- No expongas la API a Internet pública sin añadir autenticación, autorización, rate limiting y HTTPS.
- La clave de IA solo debe guardarse como variable secreta del deployment API, nunca en el frontend.
- Esta guía documenta la configuración, pero no significa que los deployments ya estén creados o que se haya validado una instancia ejecutándose en tu HomeDroid. La validación final requiere revisar los logs y probar las URLs reales.
