---
title: MediaFlow Proxy
emoji: "\U0001F4FA"
colorFrom: blue
colorTo: purple
sdk: docker
pinned: false
license: mit
---

# MediaFlow Proxy - Despliegue Gratuito en Hugging Face Spaces

Este proyecto te permite desplegar **MediaFlow Proxy** de forma totalmente gratuita en Hugging Face Spaces usando Docker.

## ¿Qué es MediaFlow Proxy?

MediaFlow Proxy es un servidor proxy de alto rendimiento para streaming de medios que soporta:
- HTTP(S) proxy genérico
- HLS (M3U8) con manipulación
- MPEG-DASH con desencriptación DRM en tiempo real
- Integración con servicios Debrid (Real-Debrid, AllDebrid)
- Compatibilidad con Stremio y sus addons

## Instrucciones de Despliegue

### Paso 1: Crear cuenta en Hugging Face
1. Ve a https://huggingface.co/ y regístrate (es gratis)

### Paso 2: Subir este proyecto a GitHub
1. Crea un repositorio nuevo en GitHub
2. Sube todos los archivos de esta carpeta

### Paso 3: Crear Space en Hugging Face
1. Ve a https://huggingface.co/new-space
2. Configura:
   - **Nombre**: Cualquier nombre (preferiblemente aleatorio para evitar bans)
   - **SDK**: Docker
   - **Template**: Blank
   - **Visibility**: Public

### Paso 4: Configurar el secreto API_PASSWORD
1. Ve a la pestaña **Settings** de tu Space
2. Busca la sección "Repository Secrets"
3. Crea un nuevo secreto:
   - **Nombre**: `API_PASSWORD`
   - **Valor**: Tu contraseña segura (ej: `mi_contraseña_segura_123`)

### Paso 5: Subir los archivos
1. Ve a la pestaña **Files** de tu Space
2. Sube los siguientes archivos:
   - `Dockerfile`
   - `requirements.txt`
   - `run.py`
   - `README.md`

### Paso 6: Obtener la URL pública
1. Espera a que el Space se construya (puede tardar unos minutos)
2. Una vez desplegado, usa la URL directa del Space como tu proxy

## Uso con Stremio y Real-Debrid

### Obtener la IP del proxy
```
https://tu-usuario-hf-mediaflow-proxy.hf.space/proxy/ip
```

### Configurar en addons compatibles
Usa la URL del proxy en addons como:
- MediaFusion
- MammaMia
- AIOStreams
- Otros addons que soporten MediaFlow Proxy

### Ejemplo de uso
```
URL del proxy: https://tu-usuario-hf-mediaflow-proxy.hf.space
Contraseña API: tu_contraseña_configurada
```

## Endpoints Principales

| Endpoint | Descripción |
|----------|-------------|
| `/proxy/ip` | Obtiene la IP pública del proxy |
| `/proxy/hls/manifest.m3u8` | Proxy para streams HLS |
| `/proxy/stream` | Proxy para streams HTTP genéricos |
| `/docs` | Documentación interactiva de la API |

## Actualizar el Proxy

Para actualizar a la última versión:
1. Ve a los **Settings** de tu Space
2. Haz clic en **"Factory Rebuild"**

## Solución de Problemas

### El Space no inicia
- Verifica que el secreto `API_PASSWORD` esté configurado
- Revisa los logs en la pestaña "Logs"

### Error de contraseña
- Asegúrate de usar la misma contraseña en el addon de Stremio

### El Space se pausa
- Los Spaces gratuitos se pausan después de inactividad
- Haz una petición a la URL para reactivarlo

---

**Nota**: Este proyecto usa la librería oficial `mediaflow-proxy` de PyPI. Todo el crédito va a los desarrolladores originales: https://github.com/mhdzumair/mediaflow-proxy
