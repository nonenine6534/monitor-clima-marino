"""Monitor de clima marino.

Evalúa si es prudente salir a navegar según viento (con rachas), oleaje y
visibilidad, explicando cada motivo, e incluye la escala Beaufort
aproximada y la tendencia de la presión entre dos observaciones.
Modelo educativo con umbrales simples, no un parte meteorológico real.
"""
from dataclasses import dataclass


@dataclass
class Observacion:
    viento_kn: float
    racha_kn: float
    oleaje_m: float
    visibilidad_km: float
    presion_hpa: float

    def __post_init__(self):
        if min(self.viento_kn, self.racha_kn, self.oleaje_m,
               self.visibilidad_km) < 0:
            raise ValueError("los valores del clima no pueden ser negativos")
        if self.racha_kn < self.viento_kn:
            raise ValueError("la racha no puede ser menor que el viento medio")


def beaufort(viento_kn):
    """Escala Beaufort aproximada a partir del viento en nudos."""
    limites = [1, 4, 7, 11, 17, 22, 28, 34, 41, 48, 56, 64]
    for fuerza, limite in enumerate(limites):
        if viento_kn < limite:
            return fuerza
    return 12


def evaluar(obs):
    """Devuelve (nivel, motivos): apto, precaución o no salir."""
    motivos = []
    nivel = 0  # 0 apto, 1 precaución, 2 no salir
    if obs.racha_kn >= 34:
        nivel = 2; motivos.append(f"rachas de {obs.racha_kn} kn (temporal)")
    elif obs.racha_kn >= 22:
        nivel = max(nivel, 1); motivos.append(f"rachas de {obs.racha_kn} kn")
    if obs.oleaje_m >= 2.5:
        nivel = 2; motivos.append(f"oleaje de {obs.oleaje_m} m")
    elif obs.oleaje_m >= 1.5:
        nivel = max(nivel, 1); motivos.append(f"oleaje de {obs.oleaje_m} m")
    if obs.visibilidad_km < 1:
        nivel = 2; motivos.append(f"visibilidad de {obs.visibilidad_km} km (niebla)")
    elif obs.visibilidad_km < 4:
        nivel = max(nivel, 1); motivos.append(f"visibilidad de {obs.visibilidad_km} km")
    nombres = ["apto para salir", "salir con precaución", "no salir"]
    return nombres[nivel], motivos


def tendencia_presion(anterior, actual):
    diferencia = actual.presion_hpa - anterior.presion_hpa
    if diferencia <= -3:
        return "bajando rápido: posible empeoramiento"
    if diferencia < 0:
        return "bajando"
    if diferencia >= 3:
        return "subiendo rápido: mejoría probable"
    if diferencia > 0:
        return "subiendo"
    return "estable"


def demo():
    casos = [
        ("Mañana tranquila", Observacion(8, 12, 0.6, 15, 1018)),
        ("Tarde movida", Observacion(18, 26, 1.8, 8, 1012)),
        ("Frente entrando", Observacion(28, 40, 3.2, 0.8, 1004)),
    ]
    anterior = None
    for nombre, obs in casos:
        nivel, motivos = evaluar(obs)
        print(f"{nombre}: Beaufort {beaufort(obs.viento_kn)}, {nivel}",
              ("(" + "; ".join(motivos) + ")") if motivos else "")
        if anterior:
            print("   Presión:", tendencia_presion(anterior, obs))
        anterior = obs


if __name__ == "__main__":
    demo()
