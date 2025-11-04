import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.my_library import saludar, sumar

class TestMyLibrary:
    def test_saludar(self):
        assert saludar("Mundo") == "Hola, Mundo!"
        assert saludar("Ana") == "Hola, Ana!"

    def test_sumar(self):
        assert sumar(2, 3) == 5
        assert sumar(-1, 1) == 0
        assert sumar(0, 0) == 0