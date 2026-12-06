"""
Pruebas unitarias de los módulos matematicas y validaciones.
Se ejecutan con: python -m unittest -v
"""
 
import math
import unittest
 
from matematicas import area_circulo, perimetro_circulo, es_primo, factorial
from validaciones import puede_votar, es_palindromo, es_email_valido
 
 
class TestMatematicas(unittest.TestCase):
 
    def test_area_circulo(self):
        self.assertAlmostEqual(area_circulo(1), math.pi)
        self.assertAlmostEqual(area_circulo(2), 4 * math.pi)
        self.assertEqual(area_circulo(0), 0)
        self.assertIsNone(area_circulo(-1))
 
    def test_perimetro_circulo(self):
        self.assertAlmostEqual(perimetro_circulo(1), 2 * math.pi)
        self.assertAlmostEqual(perimetro_circulo(5), 10 * math.pi)
        self.assertIsNone(perimetro_circulo(-3))
 
    def test_es_primo(self):
        self.assertEqual(es_primo(2), True)
        self.assertEqual(es_primo(7), True)
        self.assertEqual(es_primo(97), True)
        self.assertEqual(es_primo(1), False)
        self.assertEqual(es_primo(0), False)
        self.assertEqual(es_primo(-5), False)
        self.assertEqual(es_primo(9), False)
        self.assertEqual(es_primo(100), False)
 
    def test_factorial(self):
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(1), 1)
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial(10), 3628800)
        self.assertIsNone(factorial(-3))
 
 
class TestValidaciones(unittest.TestCase):
 
    def test_puede_votar(self):
        self.assertEqual(puede_votar(18), True)
        self.assertEqual(puede_votar(45), True)
        self.assertEqual(puede_votar(17), False)
        self.assertEqual(puede_votar(0), False)
 
    def test_es_palindromo(self):
        self.assertEqual(es_palindromo("reconocer"), True)
        self.assertEqual(es_palindromo("Anita lava la tina"), True)
        self.assertEqual(es_palindromo("Ana"), True)
        self.assertEqual(es_palindromo("Python"), False)
        self.assertEqual(es_palindromo(""), False)
 
    def test_es_email_valido(self):
        self.assertEqual(es_email_valido("angel@correo.com"), True)
        self.assertEqual(es_email_valido("26153148.ags@tecnm.edu.mx"), True)
        self.assertEqual(es_email_valido("sin-arroba.com"), False)
        self.assertEqual(es_email_valido("usuario@"), False)
        self.assertEqual(es_email_valido("@dominio.com"), False)
        self.assertEqual(es_email_valido("usuario@dominio"), False)
        self.assertEqual(es_email_valido("con espacio@mail.com"), False)
 
 
if __name__ == "__main__":
    unittest.main()