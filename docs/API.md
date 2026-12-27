# API y monitorización de Prompt Studio

## Estado actual

La versión desplegada en HomeDroid es una aplicación **Static**. El navegador puede consumir servicios HTTP externos, pero el deployment estático no crea un servidor ni publica endpoints propios. El botón «Comprobar API» realiza una consulta desde el navegador a una URL de salud indicada por el operador.

La interfaz y sus datos locales no requieren API. Para compartir datos entre dispositivos, integrar modelos IA o exponer Prompt Studio a otras aplicaciones, se necesita desplegar un backend independiente.

## Contrato recomendado para un backend futuro

Base URL de ejemplo: `https://prompt-api.example.com/api/v1`

| Método | Ruta | Propósito |
|---|---|---|
| GET | `/health` | Estado básico del proceso y disponibilidad |
| GET | `/ready` | Dependencias listas (base de datos/proveedor IA) |
| GET | `/prompts` | Listar prompts del usuario |
| POST | `/prompts` | Guardar un prompt |
| POST | `/prompts/generate` | Generar alternativas a partir de contexto |
| POST | `/replies/draft` | Formular alternativas de respuesta |
| GET | `/history` | Consultar histórico |
| POST | `/history` | Guardar un resultado en el histórico |

### Respuesta sugerida de salud

```json
{
  "status": "ok",
  "service": "prompt-studio-api",
  "version": "1.0.0",
  "timestamp": "2026-12-27T12:00:00Z",
  "checks": {
    "database": "ok",
    "ai_provider": "not_configured"
  }
}
```

`/health` debe indicar si el proceso responde. `/ready` debe devolver HTTP 200 solo cuando las dependencias obligatorias estén listas; si una dependencia crítica falla, debe responder HTTP 503 e identificar el componente sin exponer secretos.

### Ejemplo de consumo

```bash
curl -i https://prompt-api.example.com/health
curl -i https://prompt-api.example.com/ready
```

Para las rutas de datos se recomienda autenticación por usuario, autorización por recurso, validación de tamaño/formato, límites de frecuencia, HTTPS, CORS limitado a los dominios autorizados y registros sin incluir prompts privados ni tokens. Las claves de proveedores IA deben permanecer en el backend, nunca en el HTML/JavaScript público.

## Comprobación de salud desde la interfaz

1. Abrir «Historial y salud».
2. Revisar el diagnóstico local (carga de JavaScript y disponibilidad de `localStorage`).
3. Introducir la URL absoluta del endpoint `/health` del backend.
4. Pulsar «Comprobar API».
5. Revisar código HTTP, latencia y cuerpo devuelto. Si el navegador informa un error de red, verificar CORS, TLS, DNS y conectividad desde el dispositivo.

**Límite:** la prueba del navegador no reemplaza un monitor de servidor. No comprueba procesos internos, base de datos ni proveedor IA salvo que el propio backend incluya esos chequeos en su respuesta.
