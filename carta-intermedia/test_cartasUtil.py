import os
import unittest

from cartasUtil import obtenerValorCarta, obtenerPosicioImagen, analizarIntermedia, barajarCartas

CARPETA_IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")


class TestCartasUtil(unittest.TestCase):

    def test_valor_carta(self):
        self.assertEqual(obtenerValorCarta("7-2-T-2"), 2)
        self.assertEqual(obtenerValorCarta("10-3-R-3"), 3)
        self.assertEqual(obtenerValorCarta("49-K-N-13"), 13)

    def test_posicion_imagen(self):
        self.assertEqual(obtenerPosicioImagen("7-2-T-2"), 7)
        self.assertEqual(obtenerPosicioImagen("10-3-R-3"), 10)
        self.assertEqual(obtenerPosicioImagen("49-K-N-13"), 49)

    def test_analizar_intermedia(self):
        menor, mayor = "12-4-T-4", "38-10-R-10"
        self.assertEqual(analizarIntermedia(menor, mayor, "30-8-R-8"), 0)    # dentro del rango
        self.assertEqual(analizarIntermedia(menor, mayor, "9-3-N-3"), -1)    # menor
        self.assertEqual(analizarIntermedia(menor, mayor, "43-J-T-11"), 1)   # mayor
        self.assertEqual(analizarIntermedia(menor, mayor, "13-4-N-4"), -2)   # igual a la menor
        self.assertEqual(analizarIntermedia(menor, mayor, "39-10-T-10"), 2)  # igual a la mayor

    def test_mazo_completo(self):
        mazo = barajarCartas()
        self.assertEqual(len(mazo), 52)
        # cada carta apunta a una imagen distinta, de la 0 a la 51
        self.assertEqual(sorted(obtenerPosicioImagen(c) for c in mazo), list(range(52)))

    def test_volver_a_barajar_rearma_el_mazo(self):
        mazo = barajarCartas()
        for _ in range(50):
            mazo.pop()
        self.assertEqual(len(barajarCartas()), 52)

    def test_existe_imagen_de_cada_carta(self):
        for carta in barajarCartas():
            partes = carta.split("-")
            archivo = os.path.join(CARPETA_IMG, f"{partes[1]}_{partes[2]}.png")
            self.assertTrue(os.path.exists(archivo), archivo)


if __name__ == "__main__":
    unittest.main()
