# 📚 Librerías en Python - Material de Estudio (Versión Mejorada)

## Estructura de la carpeta

```
Librerias_Python/
├── 01_Random/                      → Librería estándar random
├── 02_Requests_Basico/             → Primeros pasos con requests
├── 03_Requests_Avanzado/           → Manejo de errores y búsquedas
├── 04_Paquete_Museum/              → Creación de un paquete propio
└── README.md
```

---

### 01_Random
Ejemplos progresivos con la librería **`random`**:

| Archivo                    | Qué enseña                          |
|---------------------------|-------------------------------------|
| `cards1_choice.py`        | `random.choice()`                   |
| `cards2_choices.py`       | `random.choices()`                  |
| `cards3_choices_pesos.py` | `random.choices()` con pesos        |
| `cards4_sample.py`        | `random.sample()`                   |
| `cards5_seed.py`          | Uso de `random.seed()`              |

---

### 02_Requests_Basico
Primer contacto con la librería externa **`requests`** (API del Art Institute of Chicago):

- `api_json_completo.py` → Muestra el JSON completo de la respuesta
- `api_mostrar_titulos.py` → Extrae y muestra solo los títulos

---

### 03_Requests_Avanzado
Mejoras importantes al trabajar con APIs:

- `api_manejo_errores.py` → Uso de `try/except` + `raise_for_status()` + `sys.exit`
- `api_busqueda_interactiva.py` → Búsqueda por artista (input del usuario)
- `api_busqueda_con_limite.py` → Control del número de resultados (`limit`)

---

### 04_Paquete_Museum
Ejemplo completo de **cómo crear un paquete propio**:

```
04_Paquete_Museum/
├── museum/
│   ├── __init__.py
│   ├── artists.py
│   └── artwork.py
└── search.py
```

- `artists.py` y `artwork.py` → Funciones reutilizables
- `search.py` → Script principal que importa el paquete

---

## Requisitos

```bash
pip install requests
```

**Importante:** Los ejemplos de `requests` necesitan conexión a internet.

---

## Orden recomendado de estudio

1. Empieza por **01_Random** (librería estándar, más simple)
2. Continúa con **02_Requests_Basico**
3. Luego **03_Requests_Avanzado**
4. Finaliza con **04_Paquete_Museum** (organización de código)

---

## Errores comunes

- Olvidar instalar `requests` → `ModuleNotFoundError`
- No tener internet → falla la petición
- No usar `raise_for_status()` → no se detectan errores HTTP fácilmente

¡Éxito con el aprendizaje de librerías! 🐍
