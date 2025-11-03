import re
from config.mysqlconnection import connectToMySQL
from flask import flash

class User:
    def __init__(self, data):
        self.id = data['id']
        self.first_name = data['first_name']
        self.last_name = data['last_name']
        self.email = data['email']
        self.password_hash = data['password_hash']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']

    @classmethod
    def create(cls, data):
        query = """
        INSERT INTO users (first_name, last_name, email, password_hash)
        VALUES (%(first_name)s, %(last_name)s, %(email)s, %(password_hash)s);
        """
        return connectToMySQL('login_db').query_db(query, data)

    @classmethod
    def get_by_email(cls, data):
        query = "SELECT * FROM users WHERE email = %(email)s;"
        result = connectToMySQL('login_db').query_db(query, data)
        if result:
            return cls(result[0])
        return False

    @classmethod
    def get_by_id(cls, data):
        query = "SELECT * FROM users WHERE id = %(id)s;"
        result = connectToMySQL('login_db').query_db(query, data)
        if result:
            return cls(result[0])
        return False

    @staticmethod
    def validate_registration(data):
        is_valid = True
        errors = []

        # Validar nombre
        if len(data['first_name']) < 2:
            errors.append("El nombre debe tener al menos 2 caracteres")
            is_valid = False
        elif not data['first_name'].isalpha():
            errors.append("El nombre solo puede contener letras")
            is_valid = False

        # Validar apellido
        if len(data['last_name']) < 2:
            errors.append("El apellido debe tener al menos 2 caracteres")
            is_valid = False
        elif not data['last_name'].isalpha():
            errors.append("El apellido solo puede contener letras")
            is_valid = False

        # Validar email
        email_regex = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')
        if not email_regex.match(data['email']):
            errors.append("El email no tiene un formato válido")
            is_valid = False

        # Validar contraseña (BONUS PLATA: al menos una mayúscula y un número)
        password_regex = re.compile(r'^(?=.*[A-Z])(?=.*\d).{8,}$')
        if len(data['password']) < 8:
            errors.append("La contraseña debe tener al menos 8 caracteres")
            is_valid = False
        elif not password_regex.match(data['password']):
            errors.append("La contraseña debe tener al menos una mayúscula y un número")
            is_valid = False

        # Validar confirmación de contraseña
        if data['password'] != data['confirm_password']:
            errors.append("Las contraseñas no coinciden")
            is_valid = False

        # Verificar si el email ya existe
        if User.get_by_email({'email': data['email']}):
            errors.append("Este email ya está registrado")
            is_valid = False

        return is_valid, errors

    @staticmethod
    def validate_login(data):
        is_valid = True
        errors = []

        # Validar email
        email_regex = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')
        if not email_regex.match(data['email']):
            errors.append("El email no tiene un formato válido")
            is_valid = False

        # Validar contraseña
        if len(data['password']) < 1:
            errors.append("La contraseña es requerida")
            is_valid = False

        return is_valid, errors
