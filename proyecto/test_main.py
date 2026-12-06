import unittest

from main import calcular_jornada


class CalcularJornadaTests(unittest.TestCase):
    def test_clasifica_cuarenta_horas_como_horario_estandar(self):
        recurso = ["Ana", 8, 8, 8, 8, 8]

        total, clasificacion = calcular_jornada(recurso)

        self.assertEqual(total, 40)
        self.assertEqual(clasificacion, "Horario estándar")

    def test_clasifica_mas_de_cuarenta_horas_como_sobretiempo(self):
        recurso = ["Luis", 9, 9, 9, 9, 9]

        total, clasificacion = calcular_jornada(recurso)

        self.assertEqual(total, 45)
        self.assertEqual(clasificacion, "Sobretiempo")


if __name__ == "__main__":
    unittest.main()
