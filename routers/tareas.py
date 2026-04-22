from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services import tareas as service

router = APIRouter()

class Tarea(BaseModel):
    nombre: str
    status: bool = False

@router.get("/tareas")
def obtener_tareas():
    return service.cargar_tareas()


@router.post("/tareas")
def crear_tarea(nombre: Tarea):
    return service.crear_tarea(nombre)

@router.put("/tareas/{id}")
def completar_tarea(id: int, tarea: Tarea):
    resultado = service.completar_tarea(id, tarea)

    if resultado is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    
    return resultado

@router.delete("/tareas/{id}")
def eliminar_tarea(id: int):
    resultado =  service.eliminar_tarea(id)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    
    return resultado