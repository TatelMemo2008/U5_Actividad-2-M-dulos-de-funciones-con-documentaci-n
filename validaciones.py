"""
Módulo: validaciones
Autor: Ángel Andrade
Fecha: 17 de octubre de 2026
Descripción: Funciones para validar datos: edad para votar, palíndromos
y correos electrónicos.
"""
 
import re
 
# Constantes
EDAD_MINIMA = 18
 
 
def puede_votar(edad):
    """
    Indica si una persona tiene la edad mínima para votar.
 
    Parámetros:
        edad (int): edad de la persona.
 
    Retorna:
        bool: True si la edad es 18 o más, False si es menor.
    """
    return edad >= EDAD_MINIMA
 
 
def es_palindromo(texto):
    """
    Indica si un texto se lee igual al derecho y al revés.
 
    Ignora los espacios y las mayúsculas.
 
    Parámetros:
        texto (str): texto que se quiere revisar.
 
    Retorna:
        bool: True si es un palíndromo, False si no (un texto vacío no lo es).
    """
    limpio = texto.replace(" ", "").lower()
    return limpio != "" and limpio == limpio[::-1]
 
 
def es_email_valido(email):
    """
    Revisa que un correo tenga el formato básico usuario@dominio.extension.
 
    Parámetros:
        email (str): correo que se quiere revisar (sin espacios).
 
    Retorna:
        bool: True si el formato es válido, False si no.
    """
    # \S+ es cualquier grupo de caracteres sin espacios
    patron = r"\S+@\S+\.\S+$"
    if re.match(patron, email):
        return True
    return False
 
 
if __name__ == "__main__":
    # Prueba rápida del módulo (solo se ejecuta si se corre este archivo)
    print(f"¿Puede votar con 20 años? {puede_votar(20)}")
    print(f"¿Anita lava la tina es palíndromo? "
          f"{es_palindromo('Anita lava la tina')}")
    print(f"¿ana@correo.com es válido? {es_email_valido('ana@correo.com')}")