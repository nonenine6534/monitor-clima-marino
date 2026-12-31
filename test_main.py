from main import Observacion, beaufort, evaluar, tendencia_presion


def test_beaufort():
    assert beaufort(0) == 0
    assert beaufort(10) == 3
    assert beaufort(20) == 5
    assert beaufort(70) == 12


def test_niveles():
    assert evaluar(Observacion(8, 12, 0.6, 15, 1018))[0] == "apto para salir"
    nivel, motivos = evaluar(Observacion(18, 26, 1.8, 8, 1012))
    assert nivel == "salir con precaución" and len(motivos) == 2
    nivel, motivos = evaluar(Observacion(28, 40, 3.2, 0.8, 1004))
    assert nivel == "no salir" and len(motivos) == 3


def test_tendencia_presion():
    a = Observacion(8, 12, 0.6, 15, 1018)
    b = Observacion(18, 26, 1.8, 8, 1012)
    assert "bajando rápido" in tendencia_presion(a, b)
    assert tendencia_presion(a, a) == "estable"


def test_validacion():
    try:
        Observacion(20, 10, 1, 10, 1015)  # racha menor que el viento
        assert False
    except ValueError:
        pass


if __name__ == "__main__":
    test_beaufort()
    test_niveles()
    test_tendencia_presion()
    test_validacion()
    print("OK 4 pruebas")
