# HomeDroid Deployments: servicio único (puerto 3003)

Prompt Studio se publica como **un solo deployment Python**. FastAPI atiende tanto la API (`/api/...`) como la aplicación React compilada (raíz `/`). No se crea un deployment Static separado y no se utiliza Docker.

## Configuración del deployment

En HomeDroid → Deployments → New deployment:

| Campo | Valor |
|---|---|
| Name | Prompt Studio |
| Source | Git |
| Repository | https://github.com/pru3bad0s-creator/Prompt.git |
| Branch | main |
| Runtime | Python |
| Port | 3003 |
| Build command | `sh scripts/homedroid-build.sh` |
| Start command | `sh scripts/homedroid-start.sh` |

No configures `VITE_API_URL` ni `CORS_ORIGINS`: el navegador usa rutas relativas y frontend/API comparten origen.

## Variables opcionales

- `AI_BASE_URL`: URL base de un proveedor compatible con OpenAI.
- `AI_API_KEY`: clave secreta del proveedor.
- `AI_MODEL`: identificador del modelo.
- `DATABASE_URL`: opcional; por defecto SQLite en `/var/lib/prompt-studio/prompt_studio.db`.

El directorio `/var/lib/prompt-studio` debe ser persistente y escribible por el proceso. Si HomeDroid ofrece almacenamiento persistente, asígnalo a esa ruta.

## Validación

Después de que el deployment termine correctamente:
1. Abrir `http://<IP-LAN-HOMEDROID>:3003/`; debe cargar Prompt Studio.
2. Abrir `http://<IP-LAN-HOMEDROID>:3003/health`; debe devolver JSON con `"status":"ok"`.
3. Abrir `http://<IP-LAN-HOMEDROID>:3003/docs`; debe mostrar Swagger de FastAPI.
4. Guardar un prompt y recargar la página; debe seguir en la biblioteca.
5. Importar un archivo TXT, Markdown o JSON y comprobar que aparece en Históricos.
6. Probar generación IA solo si se configuró un proveedor y sus variables.

La URL con la IP LAN solo funciona desde dispositivos con conectividad a esa red. La guía no certifica que el deployment ya esté creado o activo; la prueba final debe hacerse en HomeDroid y revisar sus logs.

## Seguridad

La versión actual no incorpora autenticación multiusuario ni aislamiento por usuario. Mantén el servicio dentro de una LAN confiable o VPN privada. No lo expongas a Internet sin autenticación, autorización, limitación de solicitudes y HTTPS. Nunca guardes la clave IA en el frontend ni en Git.
