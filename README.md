# Aplicación de Login y Registro con Flask

Una aplicación web completa construida con Flask que permite a los usuarios registrarse, iniciar sesión y cerrar sesión, con validaciones robustas y conexión a MySQL.

## 🚀 Características

- **Registro de usuarios** con validaciones estrictas
- **Inicio de sesión** seguro con hash de contraseñas
- **Protección de rutas** para páginas privadas
- **Validaciones avanzadas** incluyendo regex para contraseñas
- **Interfaz moderna** con Bootstrap y CSS personalizado
- **Manejo de sesiones** seguro
- **Mensajes flash** para feedback al usuario

## 📋 Requisitos

- Python 3.7+
- MySQL 5.7+
- pip

## 🛠️ Instalación

1. **Clona o descarga el proyecto**
   ```bash
   cd login_register_app
   ```

2. **Instala las dependencias**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configura la base de datos MySQL**
   ```sql
   CREATE DATABASE login_db;
   USE login_db;
   
   CREATE TABLE users (
       id INT AUTO_INCREMENT PRIMARY KEY,
       first_name VARCHAR(50),
       last_name VARCHAR(50),
       email VARCHAR(100) UNIQUE,
       password_hash VARCHAR(255),
       created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
       updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
   );
   ```

4. **Configura las variables de entorno**
   Crea un archivo `.env` en la raíz del proyecto con:
   ```
   DB_HOST=localhost
   DB_USER=root
   DB_PASSWORD=tu_contraseña_mysql
   DB_NAME=login_db
   SECRET_KEY=tu_clave_secreta_muy_segura_aqui
   ```

5. **Ejecuta la aplicación**
   ```bash
   python app.py
   ```

6. **Abre tu navegador**
   Ve a `http://localhost:5000`

## 🎯 Funcionalidades

### Registro de Usuario
- ✅ Validación de nombre y apellido (solo letras, min. 2 caracteres)
- ✅ Validación de email (formato válido y único)
- ✅ Validación de contraseña (min. 8 caracteres, mayúscula y número)
- ✅ Confirmación de contraseña
- ✅ Hash seguro de contraseñas con Bcrypt

### Inicio de Sesión
- ✅ Validación de email y contraseña
- ✅ Verificación de credenciales
- ✅ Manejo de sesiones

### Protección de Rutas
- ✅ Página de éxito solo para usuarios autenticados
- ✅ Redirección automática si no hay sesión

### Interfaz de Usuario
- ✅ Diseño moderno y responsive
- ✅ Mensajes de error y éxito
- ✅ Validaciones en tiempo real
- ✅ Animaciones suaves

## 🏗️ Estructura del Proyecto

```
login_register_app/
├── app.py                 # Aplicación principal Flask
├── config/
│   └── mysqlconnection.py # Conexión a MySQL
├── models/
│   └── user.py           # Modelo de usuario con validaciones
├── templates/
│   ├── index.html        # Página principal (login/registro)
│   └── success.html      # Página de bienvenida
├── static/
│   └── style.css         # Estilos personalizados
├── requirements.txt      # Dependencias Python
└── README.md            # Este archivo
```

## 🔒 Seguridad

- **Hash de contraseñas** con Flask-Bcrypt
- **Validación de entrada** en servidor y cliente
- **Protección de sesiones** con claves secretas
- **Sanitización de datos** antes de guardar en BD
- **Validaciones regex** para formatos seguros

## 🎨 Bonus Implementados

### Bonus Plata ✅
- Validación de contraseña con regex (mayúscula + número)

### Posibles Bonus Oro
- Fecha de nacimiento (validación de edad)
- Género (radio buttons)
- Términos y condiciones (checkbox)

## 🚦 Uso

1. **Registro**: Completa el formulario de registro con todos los campos
2. **Login**: Usa tu email y contraseña para iniciar sesión
3. **Dashboard**: Accede a la página de bienvenida personalizada
4. **Logout**: Cierra sesión de forma segura

## 🐛 Solución de Problemas

### Error de conexión a MySQL
- Verifica que MySQL esté ejecutándose
- Confirma las credenciales en el archivo `.env`
- Asegúrate de que la base de datos `login_db` existe

### Error de módulos
- Ejecuta `pip install -r requirements.txt`
- Verifica que estás en el entorno virtual correcto

### Error de sesión
- Verifica que `SECRET_KEY` esté configurada en `.env`
- Asegúrate de que las cookies están habilitadas en tu navegador

## 📝 Notas de Desarrollo

- La aplicación usa Flask con sesiones para mantener el estado del usuario
- Las contraseñas se hashean con Bcrypt antes de guardarse
- Todas las validaciones se realizan tanto en cliente como en servidor
- La interfaz es completamente responsive y moderna

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Si encuentras algún bug o tienes una mejora, no dudes en crear un issue o pull request.

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.
