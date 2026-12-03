# Sistema de Almacén (almacenieez)

Aplicación web para controlar el almacén de una institución: existencias de materiales, compras a proveedores y solicitudes de material por departamento, con acceso por roles.

**Tecnologías:** Python · Django (3.2, 4.2 o 5.2) · MySQL · HTML/Bootstrap (plantilla AdminKit)

## Contenido

1. [Funciones](#1-funciones)
2. [Requisitos](#2-requisitos)
3. [Instalación en tu computadora](#3-instalación-en-tu-computadora)
4. [Primer uso y usuarios](#4-primer-uso-y-usuarios)
5. [Variables de configuración](#5-variables-de-configuración)
6. [Despliegue en un servidor (producción)](#6-despliegue-en-un-servidor-producción)
7. [Actualizar y respaldar](#7-actualizar-y-respaldar)
8. [Solución de problemas](#8-solución-de-problemas)
9. [Estructura del proyecto](#9-estructura-del-proyecto)

---

## 1. Funciones

| Módulo | Qué hace |
|---|---|
| **Solicitudes** | Un usuario pide material indicando producto, fecha, unidades y departamento. Un manager la **acepta** y el sistema descuenta la existencia (valida que haya suficiente y que no se acepte dos veces). |
| **Productos** | Registro de compras: material, precio, cantidad y proveedor. Al registrar una compra nueva suma a la existencia del material. |
| **Materiales** | Catálogo de tipos de material con su existencia actual. |
| **Proveedores** | Alta, edición, detalle y baja de proveedores. |
| **Departamentos** | Alta y baja de departamentos. |
| **Usuarios** | Alta de usuarios y asignación de grupos (solo administrador). |

### Roles

| Rol (grupo) | Puede |
|---|---|
| `admin_grupo` | Todo, incluido cambiar los grupos de los usuarios |
| `manager_grupo` | Productos, materiales, proveedores, departamentos, usuarios (ver/crear) y aceptar solicitudes |
| `invitado_grupo` | Crear y ver solicitudes |

---

## 2. Requisitos

| Componente | Versión | Para qué |
|---|---|---|
| Python | 3.10 o superior | Ejecutar la aplicación |
| MySQL o MariaDB | 5.7+ / 10.3+ | Base de datos (no necesaria si solo pruebas con SQLite) |
| pip | incluido con Python | Instalar dependencias |

Dependencias de Python (`requirements.txt`): `Django` y `mysqlclient`.

> **Windows:** al instalar Python desde <https://www.python.org/downloads/> marca **"Add python.exe to PATH"**.
> MySQL: <https://dev.mysql.com/downloads/installer/> (o MariaDB: <https://mariadb.org/download/>).

---

## 3. Instalación en tu computadora

Todos los comandos se ejecutan **dentro de la carpeta que contiene `manage.py`**.

### 3.1 Descargar el proyecto

```bash
git clone <URL-DEL-REPOSITORIO>
cd <carpeta>/almacenieez
```

o descomprime el `.zip` y entra a la carpeta `almacenieez`.

### 3.2 Crear el entorno virtual

**Windows (PowerShell):**
```powershell
python -m venv venv
```
Para usar el entorno hay dos formas:

- Sin activarlo (no requiere permisos especiales): escribe `venv\Scripts\python` en lugar de `python` en todos los comandos de abajo.
- Activándolo: si PowerShell dice *"la ejecución de scripts está deshabilitada"*, corre una vez
  `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` y luego `venv\Scripts\activate`.

**Mac / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3.3 Instalar dependencias

```bash
pip install -r requirements.txt
```
(sin activar el entorno en Windows: `venv\Scripts\python -m pip install -r requirements.txt`)

> Si `mysqlclient` no se instala y solo quieres probar, instala únicamente Django (`pip install Django`) y usa la opción SQLite de abajo.

### 3.4 Elegir base de datos

#### Opción A — MySQL (recomendada, es la configuración por defecto)

Entra a MySQL como administrador y ejecuta:

```sql
CREATE DATABASE store CHARACTER SET utf8mb4;
CREATE USER 'storeuser'@'localhost' IDENTIFIED BY 'Contraseña7654/(%&/';
GRANT ALL ON store.* TO 'storeuser'@'localhost';
FLUSH PRIVILEGES;
```

Esos datos son los que trae `almacenieez/settings.py` por defecto. Si usas otros, defínelos con variables (sección 5) en lugar de editar el archivo.

#### Opción B — SQLite (solo para probar, sin instalar MySQL)

Antes de **cada** comando de la sección siguiente, en la misma terminal:

- PowerShell: `$env:USE_SQLITE=1`
- cmd: `set USE_SQLITE=1`
- Mac/Linux: `export USE_SQLITE=1`

Los datos se guardan en el archivo `db.sqlite3`.

### 3.5 Crear tablas, usuarios iniciales y arrancar

```bash
python manage.py migrate
python script_grupos.py
python manage.py runserver
```

`script_grupos.py` crea los grupos, permisos y usuarios iniciales; se puede ejecutar más de una vez sin duplicar nada.

Abre <http://127.0.0.1:8000/usuario/login/>.

---

## 4. Primer uso y usuarios

| Usuario | Contraseña inicial | Grupo |
|---|---|---|
| `administrador` | `administrador` | admin_grupo |
| `manager` | `manager` | manager_grupo |
| `invitado` | `invitado` | invitado_grupo |

**Cambia estas contraseñas antes de usar el sistema con datos reales.**

Flujo típico:

1. Como **manager**: crea *Departamentos*, *Proveedores* y *Materiales*.
2. Registra una compra en *Productos → Nuevo Producto* (esto suma la existencia al material).
3. Como **invitado**: *Solicitudes → Nueva solicitud*.
4. Como **manager**: en *Solicitudes* pulsa **Aceptar**; la existencia se descuenta.

> Un usuario creado con `createsuperuser` puede entrar, pero **no puede crear solicitudes**, porque la app necesita que exista como `Usuario`. Crea los usuarios desde la pantalla *Usuarios* o con `script_grupos.py`.

---

## 5. Variables de configuración

Todas son opcionales; sin ellas el proyecto funciona en modo desarrollo.

| Variable | Por defecto | Uso |
|---|---|---|
| `DEBUG` | `1` | Poner `0` en producción |
| `SECRET_KEY` | clave de desarrollo | **Obligatoria en producción** (secreta y única) |
| `ALLOWED_HOSTS` | `localhost`, `127.0.0.1` y `192.168.33.10` | Dominio(s) o IP(s) del servidor, separados por coma |
| `CSRF_TRUSTED_ORIGINS` | vacío | Con https: `https://midominio.com` |
| `DB_NAME` / `DB_USER` / `DB_PASSWORD` | `store` / `storeuser` / (la de arriba) | Credenciales de MySQL |
| `DB_HOST` / `DB_PORT` | `localhost` / `3306` | Servidor MySQL |
| `USE_SQLITE` | sin definir | Cualquier valor activa SQLite en lugar de MySQL |

Generar una `SECRET_KEY`:

```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

---

## 6. Despliegue en un servidor (producción)

Guía para **Ubuntu 22.04/24.04** con **gunicorn** (servidor de la app) y **nginx** (público y archivos estáticos). Reemplaza `midominio.com` por tu dominio o IP.

> `python manage.py runserver` es solo para desarrollo; **no lo uses en producción**.

### 6.1 Paquetes del sistema

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-dev build-essential pkg-config \
    default-libmysqlclient-dev mysql-server nginx git
```

### 6.2 Base de datos

Usa una contraseña **nueva y fuerte** (no la de desarrollo):

```bash
sudo mysql -e "CREATE DATABASE store CHARACTER SET utf8mb4;
CREATE USER 'storeuser'@'localhost' IDENTIFIED BY 'CAMBIA_ESTA_CONTRASEÑA';
GRANT ALL ON store.* TO 'storeuser'@'localhost'; FLUSH PRIVILEGES;"
```

### 6.3 Código y entorno

```bash
sudo mkdir -p /srv/almacen && sudo chown $USER: /srv/almacen
git clone <URL-DEL-REPOSITORIO> /srv/almacen/app        # o sube el zip y descomprímelo ahí
cd /srv/almacen/app/almacenieez        # carpeta con manage.py

python3 -m venv /srv/almacen/venv
/srv/almacen/venv/bin/pip install -r requirements.txt gunicorn
```

### 6.4 Archivo de variables

Crea `/etc/almacen.env` (`sudo nano /etc/almacen.env`):

```ini
DEBUG=0
SECRET_KEY=PEGA_AQUI_LA_CLAVE_GENERADA
ALLOWED_HOSTS=midominio.com
CSRF_TRUSTED_ORIGINS=https://midominio.com
DB_PASSWORD=CAMBIA_ESTA_CONTRASEÑA
```

Protégelo:

```bash
sudo chown root:www-data /etc/almacen.env && sudo chmod 640 /etc/almacen.env
```

> Sin https todavía, quita `CSRF_TRUSTED_ORIGINS` (o usa `http://midominio.com`).

### 6.5 Tablas, usuarios iniciales y estáticos

```bash
cd /srv/almacen/app/almacenieez
set -a; source /etc/almacen.env; set +a        # carga las variables en esta terminal

/srv/almacen/venv/bin/python manage.py migrate
/srv/almacen/venv/bin/python script_grupos.py
/srv/almacen/venv/bin/python manage.py collectstatic --noinput
sudo chown -R www-data: /srv/almacen/app/almacenieez/staticfiles
```

Entra después al sistema y **cambia las contraseñas** de `administrador`, `manager` e `invitado`.

### 6.6 gunicorn como servicio

`sudo nano /etc/systemd/system/almacen.service`:

```ini
[Unit]
Description=Sistema de Almacen (gunicorn)
After=network.target mysql.service

[Service]
User=www-data
Group=www-data
WorkingDirectory=/srv/almacen/app/almacenieez
EnvironmentFile=/etc/almacen.env
ExecStart=/srv/almacen/venv/bin/gunicorn almacenieez.wsgi:application \
          --bind 127.0.0.1:8001 --workers 3
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now almacen
sudo systemctl status almacen        # debe decir "active (running)"
```

### 6.7 nginx

`sudo nano /etc/nginx/sites-available/almacen`:

```nginx
server {
    listen 80;
    server_name midominio.com;

    location /static/ {
        alias /srv/almacen/app/almacenieez/staticfiles/;
    }

    location / {
        proxy_pass http://127.0.0.1:8001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

```bash
sudo ln -s /etc/nginx/sites-available/almacen /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t && sudo systemctl reload nginx
```

Abre `http://midominio.com/usuario/login/`.

### 6.8 HTTPS (recomendado)

Necesita un dominio apuntando al servidor:

```bash
sudo apt install -y certbot python3-certbot-nginx
sudo certbot --nginx -d midominio.com
```

Con https activo, en `/etc/almacen.env` deja `CSRF_TRUSTED_ORIGINS=https://midominio.com` y reinicia: `sudo systemctl restart almacen`.

### 6.9 Lista de verificación antes de abrirlo al público

- [ ] `DEBUG=0` y `SECRET_KEY` propia
- [ ] `ALLOWED_HOSTS` solo con tu dominio/IP
- [ ] Contraseña de MySQL nueva y contraseñas de los 3 usuarios iniciales cambiadas
- [ ] https activo
- [ ] Respaldos programados (sección 7)

---

## 7. Actualizar y respaldar

**Actualizar a una versión nueva** (en el servidor):

```bash
cd /srv/almacen/app && git pull
cd almacenieez
set -a; source /etc/almacen.env; set +a
/srv/almacen/venv/bin/pip install -r requirements.txt
/srv/almacen/venv/bin/python manage.py migrate
/srv/almacen/venv/bin/python manage.py collectstatic --noinput
sudo systemctl restart almacen
```

**Respaldo de la base de datos:**

```bash
mysqldump -u storeuser -p store > respaldo_$(date +%F).sql
```

**Restaurar:**

```bash
mysql -u storeuser -p store < respaldo_AAAA-MM-DD.sql
```

Programa el respaldo con `crontab -e` para que sea automático.

---

## 8. Solución de problemas

| Síntoma | Causa y solución |
|---|---|
| PowerShell: *"la ejecución de scripts está deshabilitada"* | `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`, o usa `venv\Scripts\python` sin activar |
| Error **400 Bad Request** al abrir el sitio | El dominio/IP no está en `ALLOWED_HOSTS`. Agrégalo con la variable `ALLOWED_HOSTS` |
| `Access denied for user 'storeuser'` | Usuario/contraseña de MySQL no coinciden con los de `settings.py` o con las variables `DB_*` |
| `Unknown database 'store'` | Falta crear la base (paso 3.4) |
| `Can't connect to MySQL server` | MySQL no está encendido (`services.msc` en Windows, `sudo systemctl start mysql` en Linux) |
| `mysqlclient` no se instala | Windows: actualiza pip (`python -m pip install -U pip`) o usa SQLite para probar. Linux: instala `default-libmysqlclient-dev`, `build-essential`, `pkg-config` |
| `ModuleNotFoundError: No module named 'django'` | El entorno virtual no está activo o no se instalaron dependencias (paso 3.3) |
| Entras pero no ves Productos/Proveedores... | Tu usuario es `invitado`. Entra como `manager` o `administrador` |
| Sale 403 al aceptar una solicitud | Solo managers/administradores pueden aceptar |
| La solicitud no se guarda (el formulario vuelve a aparecer) con un usuario de `createsuperuser` | Ese usuario no existe como `Usuario` (ver sección 4) |
| Sin estilos en producción | Falta `collectstatic` o la ruta `alias` de nginx es incorrecta; revisa permisos de `staticfiles` |
| 502 Bad Gateway en producción | gunicorn no está corriendo: `sudo systemctl status almacen` y `sudo journalctl -u almacen -n 50` |
| CSRF verification failed con https | Falta `CSRF_TRUSTED_ORIGINS=https://midominio.com` |

---

## 9. Estructura del proyecto

```
almacenieez/
├── manage.py
├── requirements.txt
├── script_grupos.py        # crea grupos, permisos y usuarios iniciales
├── almacenieez/            # configuración (settings.py, urls.py, wsgi.py)
├── solicitudes/            # solicitudes de material
├── productos/              # compras y catálogo de materiales
├── proveedores/
├── departamentos/
├── usuario/                # login, usuarios, grupos y plantilla base
└── static/                 # CSS, JS e imágenes
```

Rutas principales: `/usuario/login/`, `/solicitudes/lista/`, `/productos/lista/`, `/tipoproducto/lista/`, `/proveedores/lista/`, `/departamentos/lista/`, `/usuario/lista/`, `/admin/`.
