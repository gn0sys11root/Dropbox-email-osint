# dropbox-email-osint

![Dropbox OSINT Demo](Captura%20de%20pantalla%202025-12-19%200406416.png)

Una herramienta especializada de OSINT para enumeración de usuarios de Dropbox usando reconocimiento basado en email. Esta utilidad aprovecha la API interna de búsqueda compartida de Dropbox para identificar cuentas registradas y extraer metadatos de perfil a través de solicitudes de sesión autenticadas.

## Capacidades

*   **Resolución de Email a Cuenta**: Verifica si una dirección de email está registrada en Dropbox consultando la API interna de objetivos compartidos.
*   **Recuperación de Información de Cuenta**: Extrae datos completos del perfil incluyendo:
    *   `Nombre` y `Email`
    *   `Dropbox Account ID (dbid)`
    *   `Dropbox Team ID` (si aplica)
    *   `URL de Foto de Perfil`
    *   `Sort Key` (identificador interno)
*   **Recuperación de Recursos**: Descarga automáticamente fotos de perfil en alta resolución (128x128 por defecto).
*   **Autenticación Basada en Cookies**: Utiliza cookies de sesión del navegador exportadas para acceso autenticado a la API.
*   **Internacionalización (i18n)**: Soporte nativo para español e inglés.

## Requisitos Previos

*   Python 3.8+
*   Librería `requests`
*   Extensión de navegador [Cookie-Editor](https://cookie-editor.com/) (Chrome/Firefox/Edge)
*   Cuenta activa de Dropbox (para cookies de sesión)

## Instalación

1.  Clona el repositorio:
    ```bash
    git clone https://github.com/tuusuario/dropbox-email-osint.git
    cd dropbox-email-osint
    ```

2.  Instala las dependencias:
    ```bash
    pip install requests
    ```

## Configuración

Esta herramienta requiere cookies de sesión válidas de Dropbox exportadas desde tu navegador.

### Cómo Exportar las Cookies:

1.  **Instala la Extensión Cookie-Editor**:
    *   [Chrome Web Store](https://chrome.google.com/webstore/detail/cookie-editor/hlkenndednhfkekhgcdicdfddnkalmdm)
    *   [Firefox Add-ons](https://addons.mozilla.org/es/firefox/addon/cookie-editor/)

2.  **Inicia Sesión en Dropbox**:
    *   Abre [https://www.dropbox.com](https://www.dropbox.com) e inicia sesión con tu cuenta

3.  **Exporta las Cookies**:
    *   Haz clic en el ícono de la extensión Cookie-Editor
    *   Haz clic en el botón **"Export"**
    *   Selecciona formato **"JSON"**
    *   Guarda como `dropbox_cookies.json` en el directorio del proyecto

### Cookies Requeridas:
El script extrae automáticamente estos valores críticos del JSON:
*   `__Host-js_csrf` o `t` → Token CSRF
*   `jar` → Dropbox UID y Namespace ID (codificado en Base64)
*   Todas las cookies de sesión del dominio `dropbox.com`

## Uso

Ejecuta el script:

```bash
python dropbox_osint.py
```

Sigue las indicaciones:
1.  Selecciona idioma (Español/English)
2.  Ingresa el email objetivo
3.  Proporciona la ruta al archivo de cookies (ej: `dropbox_cookies.json`)

### Ejemplo de Salida:

```
=== INFORMACION DEL PERFIL ===
Nombre: Juan Pérez
Email: juan.perez@ejemplo.com
Dropbox Account ID: dbid:AAH4f9T1X7L8...
Dropbox Team ID: 
URL Foto Perfil: https://dl-web.dropbox.com/account_photo/get/...
Sort Key: -----V----3--F

=== DESCARGANDO RECURSOS ===
[*] Descargando dropbox_profile_dbid_AAH4f9T1X7L8....jpg
[+] Guardado: dropbox_profile_dbid_AAH4f9T1X7L8....jpg
```

## Licencia

MIT License
