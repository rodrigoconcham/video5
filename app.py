import bcrypt

def get_password_hash(password: str) -> str:
    """Generate a bcrypt hash for the given password."""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
   
    return hashed.decode('utf-8') 

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the given bcrypt hash."""
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8')) 




#Ejemplo de uso
if __name__ == "__main__":
    # Contraseña original        
    password = "MiContraseñaSegura123"
    
    hashed = get_password_hash(password)
    print(f"Hash generado: {hashed}")


    # Verificación de la contraseña
    is_valid = verify_password("MiContraseñaSegura13", hashed)
    print(f"¿La contraseña es válida? {is_valid}")  











