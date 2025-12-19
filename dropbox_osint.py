import requests
import json
import os
import base64
from urllib.parse import quote, unquote

# Internationalization Dictionary
LANG = {
    'es': {
        "creds_method": "\n[?] ¿Como deseas ingresar las cookies de Dropbox?",
        "manual": "1. Manualmente (Copiar y pegar JSON)",
        "file": "2. Desde archivo (ej: dropbox_cookies.json)",
        "select_option": "\nSelecciona una opcion (1/2): ",
        "enter_cookies": "Pega el JSON de cookies aqui: ",
        "enter_file_path": "Ingresa la ruta del archivo: ",
        "file_not_exist": "[!] El archivo {} no existe.",
        "invalid_json": "[!] JSON invalido.",
        "error_reading": "[!] Error leyendo archivo: {}",
        "invalid_option": "[!] Opcion invalida.",
        "enter_email": "[?] Ingresa el email del objetivo: ",
        "starting_search": "\n[*] Iniciando busqueda para: {}",
        "parsing_cookies": "[*] Procesando cookies...",
        "csrf_found": "[✓] CSRF Token encontrado",
        "uid_found": "[✓] Dropbox UID encontrado: {}",
        "namespace_found": "[✓] Namespace ID encontrado: {}",
        "missing_cookies": "[!] Cookies incompletas. Asegurate de estar logueado.",
        "search_error": "[!] Error en busqueda HTTP: {}",
        "user_not_found": "[-] Usuario NO encontrado en Dropbox.",
        "profile_info_header": "\n=== INFORMACION DEL PERFIL ===",
        "name": "Nombre",
        "email": "Email",
        "dbx_account_id": "Dropbox Account ID",
        "dbx_team_id": "Dropbox Team ID",
        "photo_url": "URL Foto Perfil",
        "sort_key": "Sort Key",
        "download_header": "\n=== DESCARGANDO RECURSOS ===",
        "downloading": "[*] Descargando {} desde {}...",
        "saved": "[+] Guardado: {}",
        "download_failed": "[!] Fallo descarga (Status: {})",
        "download_error": "[!] Error descargando imagen: {}",
        "process_finished": "\n[ok] Proceso finalizado.",
        "unexpected_error": "\n[!!!] Ocurrio un error inesperado: {}"
    },
    'en': {
        "creds_method": "\n[?] How do you want to enter Dropbox cookies?",
        "manual": "1. Manually (Copy and paste JSON)",
        "file": "2. From file (e.g., dropbox_cookies.json)",
        "select_option": "\nSelect an option (1/2): ",
        "enter_cookies": "Paste the cookies JSON here: ",
        "enter_file_path": "Enter file path: ",
        "file_not_exist": "[!] File {} does not exist.",
        "invalid_json": "[!] Invalid JSON.",
        "error_reading": "[!] Error reading file: {}",
        "invalid_option": "[!] Invalid option.",
        "enter_email": "[?] Enter target email: ",
        "starting_search": "\n[*] Starting search for: {}",
        "parsing_cookies": "[*] Processing cookies...",
        "csrf_found": "[✓] CSRF Token found",
        "uid_found": "[✓] Dropbox UID found: {}",
        "namespace_found": "[✓] Namespace ID found: {}",
        "missing_cookies": "[!] Incomplete cookies. Make sure you're logged in.",
        "search_error": "[!] HTTP Search Error: {}",
        "user_not_found": "[-] User NOT found on Dropbox.",
        "profile_info_header": "\n=== PROFILE INFORMATION ===",
        "name": "Name",
        "email": "Email",
        "dbx_account_id": "Dropbox Account ID",
        "dbx_team_id": "Dropbox Team ID",
        "photo_url": "Profile Photo URL",
        "sort_key": "Sort Key",
        "download_header": "\n=== DOWNLOADING RESOURCES ===",
        "downloading": "[*] Downloading {} from {}...",
        "saved": "[+] Saved: {}",
        "download_failed": "[!] Download failed (Status: {})",
        "download_error": "[!] Error downloading image: {}",
        "process_finished": "\n[ok] Process finished.",
        "unexpected_error": "\n[!!!] An unexpected error occurred: {}"
    }
}

# Global var for selected language
L = LANG['es']

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    print("""
    ██████╗ ██████╗  ██████╗ ██████╗ ██████╗  ██████╗ ██╗  ██╗
    ██╔══██╗██╔══██╗██╔═══██╗██╔══██╗██╔══██╗██╔═══██╗╚██╗██╔╝
    ██║  ██║██████╔╝██║   ██║██████╔╝██████╔╝██║   ██║ ╚███╔╝ 
    ██║  ██║██╔══██╗██║   ██║██╔═══╝ ██╔══██╗██║   ██║ ██╔██╗ 
    ██████╔╝██║  ██║╚██████╔╝██║     ██████╔╝╚██████╔╝██╔╝ ██╗
    ╚═════╝ ╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═════╝  ╚═════╝ ╚═╝  ╚═╝
              OSINT TOOL - PYTHON EDITION
    """)

def get_language_choice():
    print("\nSelect Language / Selecciona Idioma:")
    print("1. Español")
    print("2. English")
    while True:
        choice = input("\n> ").strip()
        if choice == '1':
            return 'es'
        elif choice == '2':
            return 'en'
        else:
            print("Invalid option / Opcion invalida")

def get_cookies():
    while True:
        file_path = input(L["enter_file_path"]).strip()
        if not os.path.exists(file_path):
            print(L["file_not_exist"].format(file_path))
            continue
            
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(L["error_reading"].format(e))

def extract_dropbox_tokens(cookies):
    """Extract csrf token, uid, and namespace from cookies"""
    csrf_token = ''
    dropbox_uid = ''
    namespace_id = ''
    
    for cookie in cookies:
        # Extract CSRF token
        if cookie.get('name') in ['__Host-js_csrf', 't']:
            csrf_token = cookie.get('value', '')
            print(L["csrf_found"])
        
        # Extract UID and Namespace from 'jar' cookie
        if cookie.get('name') == 'jar':
            try:
                # URL decode + Base64 decode (same as TypeScript implementation)
                decoded = unquote(cookie.get('value', ''))
                base64_decoded = base64.b64decode(decoded).decode('utf-8')
                jar_data = json.loads(base64_decoded)
                
                if isinstance(jar_data, list) and len(jar_data) > 0:
                    first_item = jar_data[0]
                    if 'uid' in first_item:
                        dropbox_uid = str(first_item['uid'])
                        print(L["uid_found"].format(dropbox_uid))
                    if 'ns' in first_item:
                        namespace_id = str(first_item['ns'])
                        print(L["namespace_found"].format(namespace_id))
            except Exception as e:
                pass
    
    return csrf_token, dropbox_uid, namespace_id

def download_image(url, filename):
    if not url:
        return
        
    try:
        print(L["downloading"].format(filename, url))
        response = requests.get(url, stream=True)
        if response.status_code == 200:
            with open(filename, 'wb') as f:
                for chunk in response.iter_content(1024):
                    f.write(chunk)
            print(L["saved"].format(filename))
        else:
            print(L["download_failed"].format(response.status_code))
    except Exception as e:
        print(L["download_error"].format(e))

def main():
    global L
    clear_screen()
    print_banner()
    
    lang_code = get_language_choice()
    L = LANG[lang_code]
    
    email = input(L["enter_email"]).strip()
    cookies = get_cookies()
    
    print(L["starting_search"].format(email))
    print(L["parsing_cookies"])
    
    # Extract required tokens from cookies
    csrf_token, dropbox_uid, namespace_id = extract_dropbox_tokens(cookies)
    
    if not csrf_token or not dropbox_uid or not namespace_id:
        print(L["missing_cookies"])
        return
    
    # Build cookie string
    cookie_string = '; '.join([f"{c['name']}={c['value']}" for c in cookies if c.get('domain', '').endswith('dropbox.com')])
    
    # Prepare headers
    headers = {
        'accept': '*/*',
        'accept-language': 'es-419,es;q=0.7',
        'content-type': 'application/json',
        'dropbox-api-path-root': json.dumps({".tag": "namespace_id", "namespace_id": namespace_id}),
        'sec-ch-ua': '"Chromium";v="142", "Brave";v="142", "Not_A Brand";v="99"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'x-csrf-token': csrf_token,
        'x-dropbox-uid': dropbox_uid,
        'cookie': cookie_string,
        'referer': 'https://www.dropbox.com/home',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36'
    }
    
    # Prepare request body
    body = {
        'query': email,
        'force_refresh': True,
        'limit': 10
    }
    
    try:
        response = requests.post(
            'https://www.dropbox.com/2/sharing/targets/search',
            headers=headers,
            json=body
        )
        
        if response.status_code != 200:
            print(L["search_error"].format(response.status_code))
            return
        
        data = response.json()
        
        # Check if user found
        if not data.get('entries') or len(data['entries']) == 0:
            print(L["user_not_found"])
            return
        
        user = data['entries'][0]
        
        # Verify it's a user and email matches
        if user.get('.tag') != 'user' or user.get('email') != email:
            print(L["user_not_found"])
            return
        
        # Display profile information
        print(L["profile_info_header"])
        print(f"{L['name']}: {user.get('name', 'N/A')}")
        print(f"{L['email']}: {user.get('email', 'N/A')}")
        print(f"{L['dbx_account_id']}: {user.get('dbx_account_id', 'N/A')}")
        print(f"{L['dbx_team_id']}: {user.get('dbx_team_id', 'N/A')}")
        print(f"{L['photo_url']}: {user.get('photo_url', 'N/A')}")
        print(f"{L['sort_key']}: {user.get('sort_key', 'N/A')}")
        
        # Download profile photo if available
        photo_url = user.get('photo_url')
        if photo_url:
            print(L["download_header"])
            account_id = user.get('dbx_account_id', 'unknown')
            # Sanitize filename - replace invalid characters
            safe_account_id = account_id.replace(':', '_').replace('/', '_').replace('\\', '_')
            download_image(photo_url, f"dropbox_profile_{safe_account_id}.jpg")
        
        print(L["process_finished"])
        
    except Exception as e:
        print(L["unexpected_error"].format(e))

if __name__ == "__main__":
    main()
