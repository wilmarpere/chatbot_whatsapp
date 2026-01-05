import unittest
from logic.contenido import obtener_contenido_tema, obtener_respuesta

class TestContenido(unittest.TestCase):

    def test_obtener_contenido_tema_existente(self):
        """Prueba obtener contenido de un tema existente."""
        resultado = obtener_contenido_tema(1, 1)
        self.assertIsNotNone(resultado)
        self.assertIn("titulo", resultado)
        self.assertIn("preguntas", resultado)

    def test_obtener_contenido_tema_no_existente(self):
        """Prueba obtener contenido de un tema que no existe."""
        resultado = obtener_contenido_tema(5, 5)
        self.assertIsNone(resultado)

    def test_obtener_respuesta_existente(self):
        """Prueba obtener respuesta de una pregunta existente."""
        resultado = obtener_respuesta(1, 1, "1")
        self.assertIsInstance(resultado, str)
        self.assertIn("Obtener certificado de formación", resultado)

    def test_obtener_respuesta_tema_no_existente(self):
        """Prueba obtener respuesta cuando el tema no existe."""
        resultado = obtener_respuesta(5, 5, "1")
        self.assertEqual(resultado, "No se encontró información para este tema.")

    def test_obtener_respuesta_pregunta_no_existente(self):
        """Prueba obtener respuesta cuando la pregunta no existe."""
        resultado = obtener_respuesta(1, 1, "999")
        self.assertEqual(resultado, "No se encontró la respuesta a esta pregunta.")

if __name__ == '__main__':
    unittest.main()