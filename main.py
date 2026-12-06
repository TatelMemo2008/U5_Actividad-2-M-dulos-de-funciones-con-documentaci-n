"""
Programa: Programa principal de funciones
Autor: Ángel Guillermo Andrade Palacios
Fecha: 6 de diciembre de 2026
Descripción: Menú que usa las funciones de los módulos matematicas y
validaciones.
"""
 
import matematicas
import validaciones
 
if __name__ == "__main__":
    opcion = 0
 
    while opcion != 3:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Funciones matemáticas")
        print("2. Validaciones")
        print("3. Salir")
        opcion = int(input("Elige una opción: "))
 
        if opcion == 1:
            print("\n1. Área de un círculo")
            print("2. Perímetro de un círculo")
            print("3. ¿Es primo?")
            print("4. Factorial")
            sub = int(input("Elige una opción: "))
 
            if sub == 1:
                radio = float(input("Radio: "))
                area = matematicas.area_circulo(radio)
                if area is None:
                    print("El radio no puede ser negativo")
                else:
                    print(f"El área es: {area:.2f}")
            elif sub == 2:
                radio = float(input("Radio: "))
                perimetro = matematicas.perimetro_circulo(radio)
                if perimetro is None:
                    print("El radio no puede ser negativo")
                else:
                    print(f"El perímetro es: {perimetro:.2f}")
            elif sub == 3:
                n = int(input("Número entero: "))
                if matematicas.es_primo(n):
                    print(f"{n} es primo")
                else:
                    print(f"{n} no es primo")
            elif sub == 4:
                n = int(input("Número entero: "))
                resultado = matematicas.factorial(n)
                if resultado is None:
                    print("El factorial no existe para números negativos")
                else:
                    print(f"{n}! = {resultado}")
            else:
                print("Opción no válida")
 
        elif opcion == 2:
            print("\n1. ¿Puede votar?")
            print("2. ¿Es palíndromo?")
            print("3. ¿Es un email válido?")
            sub = int(input("Elige una opción: "))
 
            if sub == 1:
                edad = int(input("Edad: "))
                if validaciones.puede_votar(edad):
                    print("Sí puede votar")
                else:
                    print("No puede votar")
            elif sub == 2:
                texto = input("Texto: ")
                if validaciones.es_palindromo(texto):
                    print(f"'{texto}' es un palíndromo")
                else:
                    print(f"'{texto}' no es un palíndromo")
            elif sub == 3:
                email = input("Email: ")
                if validaciones.es_email_valido(email):
                    print(f"'{email}' es un email válido")
                else:
                    print(f"'{email}' no es un email válido")
            else:
                print("Opción no válida")
 
        elif opcion == 3:
            print("Hasta luego")
        else:
            print("Opción no válida")