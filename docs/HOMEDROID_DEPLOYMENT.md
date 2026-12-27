# HomeDroid Deployments: Prompt Studio estático

Prompt Studio se publica como un único servicio de archivos estáticos. La aplicación activa está en `/index.html` y utiliza HTML, CSS y JavaScript nativos del navegador.

## Configuración

En HomeDroid → Deployments → crear o editar el deployment:

| Campo | Valor |
|---|---|
| Name | Prompt Studio |
| Source | Git |
| Repository | https://github.com/pru3bad0s-creator/Prompt.git |
| Branch | main |
| Runtime | Static |
| Port | 3003 |
| Root / Publish directory | `/` o raíz del repositorio |
| Build command | Vacío / ninguno |
| Start command | Vacío / ninguno |

No seleccionar Python, Node.js ni Docker. No ejecutar scripts de instalación. El servidor estático (Caddy) debe servir el archivo raíz `index.html`.

## Funcionalidades y limitaciones

- Biblioteca de prompts, categorías, etiquetas, búsqueda, edición y versiones.
- Importación local de archivos TXT, Markdown y JSON.
- Selección de históricos y construcción de un borrador estructurado.
- Exportación/restauración de respaldos JSON.\n- Endpoint estático `GET /health` para verificar disponibilidad HTTP; no es una API de datos ni comprueba dependencias internas.
- No requiere backend, base de datos, API key ni dependencias externas.
- Los datos viven en el almacenamiento local del navegador. No se sincronizan entre dispositivos ni se comparten entre usuarios.
- La herramienta prepara un borrador con instrucciones y contexto; no ejecuta inferencia de IA ni llama a un proveedor externo.

## Validación después del despliegue

1. Abrir `http://<IP-LAN-HOMEDROID>:3003/` y comprobar que aparece Prompt Studio.
2. Crear un prompt, editarlo y verificar que su versión aumenta.
3. Importar un TXT/Markdown/JSON y comprobar que aparece en Históricos.
4. Seleccionar un hilo y construir un borrador.
5. Exportar el respaldo JSON y comprobar que puede restaurarse.\n6. Abrir `http://<IP-LAN-HOMEDROID>:3003/health`; debe responder JSON con `status: ok`, `mode: static` y `api_backend: false`.

La modificación en GitHub no demuestra que HomeDroid ya haya desplegado la versión. Confirmar el resultado en la interfaz de Deployments y en el navegador. Si sigue apareciendo el mensaje de configuración de Python, cambiar el Runtime a Static y eliminar los comandos de build/start. Si Caddy devuelve 404, revisar que el directorio publicado sea la raíz del repositorio y que allí exista `index.html`.

## Persistencia y seguridad

El almacenamiento local depende del navegador y del dispositivo. Borrar los datos del sitio puede eliminar los prompts e históricos; exporta respaldos. No es una biblioteca multiusuario ni un servicio de almacenamiento centralizado. La IP LAN solo será accesible desde dispositivos con conectividad a esa red.
