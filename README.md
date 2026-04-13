# MediaFlow Proxy - Self-Hosted Streaming Proxy

Un servidor proxy de streaming auto-alojado para usar con Stremio y servicios Debrid como Real-Debrid.

## Características

- **Proxy HTTP(S)** genérico para streams
- **Proxy HLS/M3U8** con manipulación
- **Proxy MPEG-DASH** con desencriptación DRM
- **Integración con Real-Debrid** y AllDebrid
- **Compatible con Stremio** y addons populares
- **100% Gratuito** cuando se aloja en Render.com

## Despliegue Rápido

### Opción 1: Render.com (Recomendado - Más estable)

1. Crea cuenta en [Render.com](https://render.com)
2. Conecta tu cuenta de GitHub
3. Crea un nuevo **Web Service** desde este repositorio
4. Selecciona **Docker** como runtime
5. Añade la variable de entorno:
   - `API_PASSWORD` = `tu_contraseña_segura`
6. ¡Despliega!

### Opción 2: Hugging Face Spaces

1. Crea un Space en [Hugging Face](https://huggingface.co/new-space)
2. Selecciona **Docker** como SDK
3. Sube los archivos: `Dockerfile`, `run.py`, `requirements.txt`
4. Configura el secreto `API_PASSWORD` en Settings

## Uso con Stremio

### Addons compatibles:
- MediaFusion
- MammaMia
- AIOStreams

### Configuración:
```
Proxy URL: https://tu-proxy.onrender.com
API Password: tu_contraseña_configurada
```

## Endpoints

| Endpoint | Descripción |
|----------|-------------|
| `/proxy/ip` | Obtiene la IP pública del proxy |
| `/proxy/hls/manifest.m3u8` | Proxy para streams HLS |
| `/proxy/stream` | Proxy para streams HTTP |
| `/docs` | Documentación interactiva |

## Verificar que funciona

```bash
# Ver la IP del proxy (debe ser diferente a tu IP real)
curl "https://tu-proxy.onrender.com/proxy/ip?api_password=tu_contraseña"
```

## Archivos incluidos

```
mediaflow-proxy/
| - Dockerfile       # Configuración del contenedor
| - run.py           # Punto de entrada
| - requirements.txt # Dependencias Python
| - README.md        # Este archivo
| - render.yaml      # Configuración para Render.com
```

## Notas importantes

- El plan gratuito de Render "duerme" después de 15 min de inactividad
- La primera petición después de dormir tarda ~30 segundos
- 750 horas gratis al mes (suficiente para uso personal)

---

Basado en [mediaflow-proxy](https://github.com/mhdzumair/mediaflow-proxy) por mhdzumair
