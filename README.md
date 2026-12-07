# Aplicaciones de escritorio en Python con Tkinter

Tres aplicaciones con interfaz gráfica hechas en **Python** con **Tkinter** y **Pillow**: un juego de cartas con apuestas, un juego de dados para dos jugadores y un registro de notas con validaciones. Cada una separa la interfaz de la lógica (módulos `util`) y las dos con lógica de negocio tienen **pruebas automáticas con `unittest`**.

## 1. Carta Intermedia

![Carta Intermedia](capturas/carta-intermedia.png)

Juego de apuestas con una baraja de 52 cartas. Se sacan dos cartas y el jugador apuesta a que la tercera caerá **entre las dos**.

| Resultado de la tercera carta | Efecto |
|---|---|
| Está entre las dos | Gana lo apostado |
| Es menor o mayor que ambas | Pierde lo apostado |
| Es igual a una de las dos | Pierde el **doble** |

- Empieza con 200 monedas. La apuesta mínima es 20 y la máxima, la mitad de lo que se tiene; se valida y se avisa con un mensaje si no se cumple.
- Cada carta se representa como un texto `posición-figura-palo-valor` (por ejemplo `38-10-R-10`); la posición indica qué imagen mostrar y el valor sirve para comparar.
- Cuando quedan menos de 3 cartas se vuelve a barajar el mazo completo. Si el jugador ya no puede cubrir la apuesta mínima, empieza una partida nueva.

**Archivos:** [`cartaIntermedia.py`](carta-intermedia/cartaIntermedia.py) (interfaz) · [`cartasUtil.py`](carta-intermedia/cartasUtil.py) (baraja y reglas) · [`imagenesUtil.py`](carta-intermedia/imagenesUtil.py) (carga y redimensiona imágenes) · [`test_cartasUtil.py`](carta-intermedia/test_cartasUtil.py)

## 2. Juego de dados

![Juego de dados](capturas/juego-dados.png)

Dos jugadores lanzan su dado; el número mayor gana la ronda y **el primero en ganar 3 rondas gana la partida** (se muestra una imagen de ganador y otra de perdedor). Los botones se habilitan y deshabilitan según el turno para que nadie lance dos veces.

**Archivos:** [`juegoDados.py`](juego-dados/juegoDados.py) · [`utilitariosImagen.py`](juego-dados/utilitariosImagen.py)

## 3. Registro de notas

| Registro con validaciones | Lista del curso |
|---|---|
| ![Registro](capturas/registro-notas-validacion.png) | ![Lista](capturas/registro-notas-lista.png) |

Formulario con pestañas (`ttk.Notebook`) para registrar estudiantes y calcular su promedio.

- **Validaciones campo por campo** con el mensaje de error junto al campo: cédula de 10 caracteres, nombres de al menos 3, notas entre 0 y 10, inasistencias enteras no negativas.
- **Promedio:** las tres notas más una cuarta nota de asistencia (0 faltas → 10, 1 a 3 → 9, 4 o 5 → 8, más de 5 → 7).
- **Buscar** por cédula, **evitar duplicados** y una pestaña **Lista** (`ttk.Treeview`) con todos los estudiantes y el promedio del curso.
- Los datos de ejemplo son ficticios.

**Archivos:** [`registroNotas.py`](registro-notas/registroNotas.py) · [`utilNotas.py`](registro-notas/utilNotas.py) · [`test_utilNotas.py`](registro-notas/test_utilNotas.py)

## Cómo ejecutarlo

**Requisitos:** Python 3.10 o superior (Tkinter viene incluido en Python para Windows) y Pillow.

```bash
pip install -r requirements.txt

python carta-intermedia/cartaIntermedia.py
python juego-dados/juegoDados.py
python registro-notas/registroNotas.py
```

Las imágenes se cargan desde la carpeta `img/` de cada programa, así que funcionan desde cualquier ubicación.

### Pruebas

```bash
python -m unittest discover -s carta-intermedia -v
python -m unittest discover -s registro-notas -v
```

Cubren el valor y la posición de las cartas, los cinco resultados posibles de la tercera carta, que el mazo tenga 52 cartas distintas con su imagen, el cálculo del promedio según las faltas, el promedio del curso y la búsqueda por cédula.

## Estructura

```
python-tkinter/
├── carta-intermedia/   # juego de cartas + img/ + pruebas
├── juego-dados/        # juego de dados + img/
├── registro-notas/     # formulario de notas + pruebas
├── capturas/           # imágenes de este README
└── requirements.txt
```

## Tecnologías

Python · Tkinter (`ttk`, `Notebook`, `Treeview`, `messagebox`) · Pillow · unittest
