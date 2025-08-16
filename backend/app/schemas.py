from pydantic import BaseModel, Field
from typing import List

class InvestmentItem(BaseModel):
    nombre: str = Field(..., description="Nombre del proyecto/inversión")
    peso: int = Field(..., ge=0, description="Costo requerido (entero, >= 0)")
    ganancia: int = Field(..., ge=0, description="Beneficio esperado (entero, >= 0)")

class OptimizationRequest(BaseModel):
    capacidad: int = Field(..., ge=0, description="Límite presupuestario total (>= 0)")
    objetos: List[InvestmentItem] = Field(..., min_items=1, description="Lista de proyectos/inversiones")

class OptimizationResponse(BaseModel):
    seleccionados: list[str]
    ganancia_total: int
    peso_total: int
