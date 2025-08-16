from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .schemas import OptimizationRequest, OptimizationResponse
from .optimizer import optimize_knapsack

app = FastAPI(
    title="Microservicio de Optimización de Portafolio",
    version="1.0.0",
    description="Resuelve el problema de selección óptima de proyectos (0/1 knapsack) con restricción presupuestaria."
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", tags=["health"])
def health():
    return {"status": "ok", "service": "optimizador", "version": "1.0.0"}

@app.post("/optimizar", response_model=OptimizationResponse, tags=["optimización"])
def optimizar(payload: OptimizationRequest):
    
    if payload.capacidad < 0:
        raise HTTPException(status_code=400, detail="La capacidad no puede ser negativa.")
    if not payload.objetos:
        raise HTTPException(status_code=400, detail="La lista de objetos/proyectos no puede estar vacía.")

    for idx, obj in enumerate(payload.objetos, start=1):
        if obj.peso < 0:
            raise HTTPException(status_code=400, detail=f"El 'peso' (costo) del objeto {idx} no puede ser negativo.")
        if obj.ganancia < 0:
            raise HTTPException(status_code=400, detail=f"La 'ganancia' del objeto {idx} no puede ser negativa.")
        if not obj.nombre or not obj.nombre.strip():
            raise HTTPException(status_code=400, detail=f"El 'nombre' del objeto {idx} es obligatorio.")

    seleccionados, ganancia_total, peso_total = optimize_knapsack(
        capacidad=payload.capacidad,
        items=[{"nombre": o.nombre, "peso": o.peso, "ganancia": o.ganancia} for o in payload.objetos]
    )

    return OptimizationResponse(
        seleccionados=seleccionados,
        ganancia_total=ganancia_total,
        peso_total=peso_total
    )
