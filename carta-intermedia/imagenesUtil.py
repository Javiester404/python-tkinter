import os
from PIL import Image, ImageTk

# Las imágenes están en la carpeta "img" junto a este archivo,
# así el programa funciona en cualquier computadora.
PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")

def obtenerImagen(nombre,ancho=300):
    imagen = Image.open(os.path.join(PATH, nombre))
    porcentaje = (ancho / float(imagen.size[0]))
    alto = int((float(imagen.size[1]) * float(porcentaje)))
    imagenModificada=imagen.resize((ancho, alto), Image.Resampling.LANCZOS)
    photoImg=ImageTk.PhotoImage(imagenModificada)
    return photoImg
