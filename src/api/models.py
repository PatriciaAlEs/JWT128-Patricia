from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from flask_bcrypt import generate_password_hash, check_password_hash # importamos las funciones de bycrypt (para generar y para chequear)

db = SQLAlchemy()

class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(nullable=False)

    def create_password_hash(self, password): 
        self.password_hash = generate_password_hash(password).decode('utf-8') 
    # referenciamos al atributo de password password_hash y llamamos a la funcion de generar el hasheo propia de bycrypt

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    # Retornamos la función propia de bcrypt `check_password_hash` y le pasamos dos parámetros: `self.password_hash`, que es el hash de la contraseña almacenado en la tabla User, y `password`, que es la contraseña en texto plano que introduce el usuario.


    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            # do not serialize the password, its a security breach
        }