# Monitor de clima marino

Evalúa viento, oleaje y visibilidad para salir a navegar.

Categoría: Barcos y radares. Proyecto de Carlos Destrades (nonenine6534), parte de su serie de 70 repositorios de práctica.

## Problema que resuelve

Antes de salir a navegar hay que juntar varias señales — viento y sus
rachas, oleaje y visibilidad — y decidir con motivos, no con una corazonada.
El monitor clasifica la observación en «apto», «con precaución» o «no
salir» explicando qué factor manda, añade la fuerza Beaufort aproximada
y la tendencia de la presión entre dos observaciones (una caída rápida
anuncia empeoramiento).

## Cómo correrlo

```bash
python3 main.py        # demo
python3 test_main.py   # 4 pruebas, sin dependencias
```

## Ejemplo de salida

```text
Mañana tranquila: Beaufort 3, apto para salir
Tarde movida: Beaufort 5, salir con precaución (rachas de 26 kn; oleaje de 1.8 m)
   Presión: bajando rápido: posible empeoramiento
Frente entrando: Beaufort 7, no salir (rachas de 40 kn (temporal); oleaje de 3.2 m; visibilidad de 0.8 km (niebla))
   Presión: bajando rápido: posible empeoramiento
```

## Nota

Modelo educativo con umbrales simples y datos de ejemplo; no sustituye
al parte meteorológico marítimo oficial.
