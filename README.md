# Microservicio de Optimización de Portafolio (0/1 Knapsack)

**Universidad de las Fuerzas Armadas ESPE – Examen Final – 15/08/2025**

Este proyecto implementa un microservicio **/optimizar (POST)** que, dada una `capacidad` (presupuesto) y una lista de `objetos` (proyectos con costo y ganancia), devuelve la combinación óptima que **maximiza la ganancia sin exceder el presupuesto**. Incluye:

- Backend con **FastAPI** (Python) y algoritmo por **Programación Dinámica**.
- Frontend (HTML/CSS/JS) con formulario dinámico, tabla de resultados y **gráfico de barras** opcional.
- **Docker** (API + frontend estático) y **docker-compose**.
- **Pruebas** (pytest): casos de éxito y límites.
- Documentación **OpenAPI** automática (Swagger) y **colección Postman**.


## 2 Ejecutar **sin Docker** (rápido)

### Backend (FastAPI)
Requisitos: Python 3.10+
```bash
cd backend
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
# source .venv/bin/activate

pip install -r requirements.txt
uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
```
Verifica en el navegador: `http://localhost:8000/docs` (Swagger UI).

### Frontend (estático)
Opción 1: Abre `frontend/index.html` directamente en el navegador (recomendado Chrome/Edge).  
Opción 2: Servidor simple (requiere Node.js):
```bash
npx http-server ./frontend -p 8080
```
Luego abre `http://localhost:8080`.

> El frontend envía peticiones a `http://localhost:8000/optimizar`. El backend ya trae CORS habilitado.

---

## 3 Ejecutar **con Docker**

Requisitos: Docker + Docker Compose.
```bash
docker compose up --build
```
- API: http://localhost:8000 (docs en `/docs`)
- Frontend: http://localhost:8080

> El frontend corre en Nginx y llama al backend publicado en el puerto 8000 del host (CORS habilitado).

---

## 4 Especificación de API (OpenAPI/Swagger)

- Swagger UI: `http://localhost:8000/docs`
- OpenAPI JSON: `http://localhost:8000/openapi.json`

**Endpoint principal**: `POST /optimizar`  
**Body (JSON):**
```json
{
  "capacidad": 10000,
  "objetos": [
    {"nombre": "A", "peso": 2000, "ganancia": 1500},
    {"nombre": "B", "peso": 4000, "ganancia": 3500},
    {"nombre": "C", "peso": 5000, "ganancia": 4000},
    {"nombre": "D", "peso": 3000, "ganancia": 2500}
  ]
}
```

**Respuesta 200:**
```json
{
  "seleccionados": ["B", "C"],
  "ganancia_total": 7500,
  "peso_total": 9000
}
```

**Errores comunes:**
- 400 `La capacidad no puede ser negativa.`
- 400 `La lista de objetos/proyectos no puede estar vacía.`
- 400 `El 'peso' ... no puede ser negativo.`
- 400 `La 'ganancia' ... no puede ser negativa.`

---

## 5 Pruebas (pytest)

```bash
cd backend
# activar venv si no está activo
pytest -q
```

Cubre:
- 3 casos de éxito del enunciado.
- Casos límite: capacidad = 0, item con peso = 0, validaciones API.

---

## 6 Ejemplos listos (curl)

### Caso de Éxito 1
```bash
curl -X POST http://localhost:8000/optimizar -H "Content-Type: application/json" -d @- << 'EOF'
{
  "capacidad": 10000,
  "objetos": [
    {"nombre": "Fondo_A", "peso": 2000, "ganancia": 1500},
    {"nombre": "Fondo_B", "peso": 4000, "ganancia": 3500},
    {"nombre": "Fondo_C", "peso": 5000, "ganancia": 4000},
    {"nombre": "Fondo_D", "peso": 3000, "ganancia": 2500},
    {"nombre": "Fondo_E", "peso": 1500, "ganancia": 1800}
  ]
}
EOF
```

### Caso de Éxito 2
```bash
curl -X POST http://localhost:8000/optimizar -H "Content-Type: application/json" -d @- << 'EOF'
{
  "capacidad": 8000,
  "objetos": [
    {"nombre": "Acción_X", "peso": 1000, "ganancia": 800},
    {"nombre": "Acción_Y", "peso": 2500, "ganancia": 2200},
    {"nombre": "Acción_Z", "peso": 3000, "ganancia": 2800},
    {"nombre": "Bono_P", "peso": 4000, "ganancia": 3000},
    {"nombre": "Bono_Q", "peso": 1500, "ganancia": 1200}
  ]
}
EOF
```

### Caso de Éxito 3
```bash
curl -X POST http://localhost:8000/optimizar -H "Content-Type: application/json" -d @- << 'EOF'
{
  "capacidad": 5000,
  "objetos": [
    {"nombre": "Cripto_1", "peso": 500, "ganancia": 700},
    {"nombre": "Cripto_2", "peso": 800, "ganancia": 1000},
    {"nombre": "ETF_1", "peso": 1500, "ganancia": 1300},
    {"nombre": "ETF_2", "peso": 2000, "ganancia": 1800},
    {"nombre": "NFT_Alpha", "peso": 3000, "ganancia": 2500}
  ]
}
EOF
```

---

