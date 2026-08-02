# Movimiento nativo en PowerPoint

## Principios

- Usar movimiento para controlar atención, revelar causalidad o acompañar una explicación.
- Reservar transiciones para cambios de slide o sección.
- Usar animaciones al clic cuando el presentador deba controlar el ritmo.
- Preferir `Fade`, `Appear` y `Wipe`. Usar movimiento direccional solo cuando represente una relación espacial.
- Evitar rebotes, giros, zooms dramáticos y secuencias largas sin valor pedagógico.
- Mantener cada secuencia operable por otra persona desde PowerPoint.

## Manifest

Nombrar las formas de manera estable durante la construcción. Crear un JSON:

```json
{
  "clear_existing": false,
  "transitions": [
    {
      "slide": 1,
      "effect": "ppEffectFadeSmoothly",
      "speed": "ppTransitionSpeedMedium",
      "advance": "click"
    }
  ],
  "animations": [
    {
      "slide": 2,
      "shape": "concepto_1",
      "effect": "msoAnimEffectFade",
      "trigger": "msoAnimTriggerOnPageClick",
      "level": "msoAnimateLevelNone",
      "duration": 0.35,
      "delay": 0
    }
  ]
}
```

Usar nombres de enumeraciones de PowerPoint. `apply_motion.ps1` rechaza slides o formas inexistentes y no debe guardarse parcialmente ante un error. `inspect_motion.ps1` genera evidencia estructural de la secuencia.

## Validación

1. Confirmar que el conteo y orden del manifest coincidan con la inspección.
2. Abrir el deck en PowerPoint de escritorio.
3. Ejecutar modo presentación para cada secuencia representativa y todas las interacciones críticas.
4. Comprobar que los clics no revelen respuestas antes de tiempo ni oculten contexto necesario.
5. Corregir y volver a inspeccionar.

