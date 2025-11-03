from flask import Flask, render_template, request, redirect, session, flash
from flask_bcrypt import Bcrypt
from models.user import User
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'tu_clave_secreta_aqui')

# Inicializar Bcrypt para hashing de contraseñas
bcrypt = Bcrypt(app)

@app.route('/')
def index():
    # Si el usuario ya está logueado, redirigir a success
    if 'user_id' in session:
        return redirect('/success')
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():
    # Obtener datos del formulario
    data = {
        'first_name': request.form['first_name'],
        'last_name': request.form['last_name'],
        'email': request.form['email'],
        'password': request.form['password'],
        'confirm_password': request.form['confirm_password']
    }
    
    # Validar datos
    is_valid, errors = User.validate_registration(data)
    
    if not is_valid:
        for error in errors:
            flash(error, 'Error')
        return redirect('/')
    
    # Hashear contraseña
    password_hash = bcrypt.generate_password_hash(data['password'])
    
    # Preparar datos para la base de datos
    user_data = {
        'first_name': data['first_name'],
        'last_name': data['last_name'],
        'email': data['email'],
        'password_hash': password_hash
    }
    
    # Crear usuario en la base de datos
    user_id = User.create(user_data)
    
    if user_id:
        # Guardar user_id en la sesión
        session['user_id'] = user_id
        flash('¡Registro exitoso!', 'success')
        return redirect('/success')
    else:
        flash('Error al crear el usuario', 'error')
        return redirect('/')

@app.route('/login', methods=['POST'])
def login():
    # Obtener datos del formulario
    data = {
        'email': request.form['email'],
        'password': request.form['password']
    }
    
    # Validar datos básicos
    is_valid, errors = User.validate_login(data)
    
    if not is_valid:
        for error in errors:
            flash(error, 'error')
        return redirect('/')
    
    # Buscar usuario por email
    user = User.get_by_email({'email': data['email']})
    
    if not user:
        flash('Email o contraseña incorrectos', 'error')
        return redirect('/')
    
    # Verificar contraseña
    if not bcrypt.check_password_hash(user.password_hash, data['password']):
        flash('Email o contraseña incorrectos', 'error')
        return redirect('/')
    
    # Guardar user_id en la sesión
    session['user_id'] = user.id
    flash('¡Inicio de sesión exitoso!', 'success')
    return redirect('/success')

@app.route('/success')
def success():
    # Proteger la ruta - solo usuarios logueados
    if 'user_id' not in session:
        flash('Debes iniciar sesión para acceder a esta página', 'error')
        return redirect('/')
    
    # Obtener información del usuario
    user = User.get_by_id({'id': session['user_id']})
    if not user:
        session.clear()
        flash('Usuario no encontrado', 'error')
        return redirect('/')
    
    return render_template('success.html', user=user)

@app.route('/logout')
def logout():
    # Limpiar la sesión
    session.clear()
    flash('Has cerrado sesión exitosamente', 'info')
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
