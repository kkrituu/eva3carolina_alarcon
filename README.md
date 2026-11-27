# Encargo TA_6 – Aplicación web con Flask

Aplicación Flask con un menú principal de dos botones:

- **Ejercicio 1:** recibe 3 notas (10 a 70) y una asistencia (0 a 100 %), calcula el promedio y muestra **APROBADO** si el promedio es ≥ 40 y la asistencia es ≥ 75 %; en otro caso, **REPROBADO**.
- **Ejercicio 2:** recibe 3 nombres diferentes y muestra el que tiene más caracteres (letras) y cuántos tiene.

## Estructura

```
TA6_Flask/
├── main.py              # Rutas y lógica en Python
├── requirements.txt     # Dependencias (pip)
├── static/
│   └── css/
│       └── estilos.css  # Estilos, cargados en base.html
└── templates/
    ├── base.html        # Plantilla base con bloques
    ├── index.html       # Menú principal
    ├── ejercicio1.html  # Formulario de notas
    ├── ejercicio2.html  # Formulario de nombres
    └── 404.html         # Página de error
```

## Rutas

| Ruta | Método | Descripción |
|---|---|---|
| `/` | GET | Menú principal |
| `/ejercicio1` | GET / POST | Formulario y resultado del ejercicio 1 |
| `/ejercicio2` | GET / POST | Formulario y resultado del ejercicio 2 |
| `/ejercicio/<int:numero>` | GET | Parámetro por URL: redirige al ejercicio 1 o 2; otro número aborta con 404 |
| `/historial/<ejercicio>/limpiar` | POST | Borra los registros guardados en memoria |

## Cómo ejecutar

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
python main.py
```

Luego abre http://127.0.0.1:5000 en el navegador.
