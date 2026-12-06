"""
Módulo: matematicas
Autor: Ángel Guillermo Andrade Palacios
Fecha: 6 de diciembre de 2026
Descripción: Funciones matemáticas: área y perímetro de un círculo,
números primos y factorial.
"""
 
import math
 
 
def area_circulo(radio):
    """
    Calcula el área de un círculo.
 
    Parámetros:
        radio (float): radio del círculo.
 
    Retorna:
        float: el área del círculo, o None si el radio es negativo.
    """
    if radio < 0:
        return None
    return math.pi * radio ** 2
 
 
def perimetro_circulo(radio):
    """
    Calcula el perímetro de un círculo.
 
    Parámetros:
        radio (float): radio del círculo.
 
    Retorna:
        float: el perímetro del círculo, o None si el radio es negativo.
    """
    if radio < 0:
        return None
    return 2 * math.pi * radio
 
 
def es_primo(n):
    """
    Indica si un número es primo.
 
    Parámetros:
        n (int): número que se quiere revisar.
 
    Retorna:
        bool: True si n es primo y False si no lo es.
    """
    # Los números menores que 2 no son primos
    if n < 2:
        return False
 
    # Basta con probar divisores hasta la raíz cuadrada de n
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True
 
 
def factorial(n):
    """
    Calcula el factorial de un número.
 
    Parámetros:
        n (int): número entero (0! = 1).
 
    Retorna:
        int: el factorial de n, o None si n es negativo.
    """
    if n < 0:
        return None
 
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado
 
 
if __name__ == "__main__":
    # Prueba rápida del módulo (solo se ejecuta si se corre este archivo)
    print(f"Área del círculo de radio 5: {area_circulo(5):.2f}")
    print(f"Perímetro del círculo de radio 5: {perimetro_circulo(5):.2f}")
    print(f"¿7 es primo? {es_primo(7)}")
    print(f"Factorial de 5: {factorial(5)}")