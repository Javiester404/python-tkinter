import unittest

from utilNotas import buscarEstudiante, calcularTotal, calcularPromedioCurso


class TestUtilNotas(unittest.TestCase):

    def test_nota_de_asistencia_segun_faltas(self):
        # la cuarta nota depende de las faltas: 0 -> 10, 1 a 3 -> 9, 4 o 5 -> 8, más de 5 -> 7
        esperado = {0: 7.5, 1: 7.25, 2: 7.25, 3: 7.25, 4: 7.0, 5: 7.0, 6: 6.75, 7: 6.75}
        for faltas, promedio in esperado.items():
            self.assertEqual(calcularTotal(5, 5, 10, faltas), promedio, f"faltas={faltas}")

    def test_promedio_del_curso(self):
        estudiantes = ["1000000001#Ana#Torres#10#10#10#0#10"]
        self.assertEqual(calcularPromedioCurso(estudiantes), 10)
        estudiantes.append("1000000002#Luis#Paredes#5#5#10#0#7.5")
        self.assertEqual(calcularPromedioCurso(estudiantes), 8.75)
        estudiantes.append("1000000003#Sofia#Vega#5#5#10#3#7.25")
        self.assertEqual(calcularPromedioCurso(estudiantes), 8.25)

    def test_buscar_estudiante(self):
        estudiantes = ["1000000001#Ana#Torres#10#10#10#0#10"]
        self.assertEqual(buscarEstudiante("1000000001", estudiantes), estudiantes[0])
        self.assertIsNone(buscarEstudiante("9999999999", estudiantes))


if __name__ == "__main__":
    unittest.main()
