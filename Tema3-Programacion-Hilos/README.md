# PSPRO – Tema 3: Programación de hilos

2.º DAM · IES Nervión · Curso 2026–2027 · RA2

17 ejemplos de Python, numerados igual que en el [documento de teoría](https://docs.google.com/document/d/1SSGK4t5XVQrkbwbEXARXuwhpO9xOcKjs11cdaxoMq3g/edit).

## Cómo ejecutar
1. Descomprime el ZIP y abre la carpeta `Tema3-Programacion-Hilos` con Visual Studio Code.
2. Selecciona un intérprete de Python 3.
3. Abre la terminal y ejecuta los archivos individualmente, por ejemplo:

```bash
python 00_secuencial.py
python 01_primeros_hilos.py
```

En Windows puedes usar `py`; en macOS, `python3`. No es necesario instalar paquetes externos.

## Orden de trabajo
- `00_secuencial.py`
- `01_primeros_hilos.py`
- `02_parametros.py`
- `03_estados.py`
- `04_datos_compartidos.py`
- `05_condicion_carrera.py`
- `06_lock.py`
- `07_rlock_deadlock.py`
- `08_semaphore.py`
- `09_event.py`
- `10_barrier.py`
- `11_condition.py`
- `12_queue.py`
- `13_priority_queue.py`
- `14_thread_pool.py`
- `15_debug.py`
- `16_pedidos.py`

## Observaciones
- El orden de los mensajes de los hilos puede cambiar entre ejecuciones.
- El ejemplo 05 reproduce intencionadamente una condición de carrera: el contador vale 1 en vez de 2.
- El ejemplo 06 protege el contador con Lock: debe valer 300.
- El ejemplo 15 registra deliberadamente una excepción por división entre cero; finaliza con `Tests passed`.
- El ejemplo 16 debe mostrar `Total: 95` y superar ambas comprobaciones assert.
- Ejecuta el ejemplo 07 tal como se entrega; cambiar RLock por Lock provoca un bloqueo.

Todos los ejemplos se han ejecutado individualmente en Python 3.13.5 y han finalizado correctamente. Los resultados dependientes de la planificación pueden variar.
