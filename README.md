# Proyecto funciones

Proyecto de la Unidad 5 de Fundamentos de Programación. Tiene dos módulos con
funciones documentadas (`matematicas.py` y `validaciones.py`), un programa
principal que los usa y pruebas unitarias.

## Instalación

Solo se necesita Python 3.10 o más nuevo. El proyecto usa únicamente módulos
de la biblioteca estándar (`math`, `re` y `unittest`), así que no hay que
instalar nada más.

## Uso

Desde la carpeta del proyecto:

```
python main.py
python -m unittest -v
```

La primera línea abre el programa con su menú y la segunda corre las pruebas
unitarias. Cada módulo también se puede ejecutar solo (por ejemplo,
`python matematicas.py`) para ver una prueba rápida de sus funciones.

## Estructura del proyecto

```
proyecto_funciones/
├── matematicas.py     # módulo de funciones matemáticas
├── validaciones.py    # módulo de validaciones
├── main.py            # programa principal con un menú
├── test_modulos.py    # pruebas unitarias
└── README.md          # esta documentación
```

## Funciones

**matematicas.py**

- `area_circulo(radio)`: área de un círculo (devuelve `None` si el radio es
  negativo).
- `perimetro_circulo(radio)`: perímetro de un círculo (devuelve `None` si el
  radio es negativo).
- `es_primo(n)`: `True` si `n` es primo, `False` si no.
- `factorial(n)`: factorial de `n` (devuelve `None` si `n` es negativo).

**validaciones.py**

- `puede_votar(edad)`: `True` si la edad es 18 o más.
- `es_palindromo(texto)`: `True` si el texto es palíndromo, sin contar
  espacios ni mayúsculas.
- `es_email_valido(email)`: `True` si el correo tiene formato
  `usuario@dominio.extension`.

## Pruebas

`test_modulos.py` revisa cada función con casos normales, casos límite (como
0, 1 o números negativos) y datos inválidos.

## Autor

Ángel Guillermo Andrade Palacios