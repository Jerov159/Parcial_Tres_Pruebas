from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from src.database.config import engine, get_db
from src.database.models import Base
from src.database.repositorio import ReservasRepositorio

app = FastAPI()


@app.on_event("startup")
def create_tables() -> None:
    Base.metadata.create_all(bind=engine)


class ReservaInput(BaseModel):
    cliente_email: str
    zona: str
    cantidad: int


@app.post("/reservas/{evento_id}", status_code=201)
def crear_reserva(
    evento_id: str, reserva: ReservaInput, db: Session = Depends(get_db)
) -> dict[str, str | int]:
    if reserva.zona not in ["VIP", "General"]:
        raise HTTPException(status_code=400, detail="Zona invalida")
    if reserva.cantidad < 1:
        raise HTTPException(status_code=400, detail="Cantidad invalida")

    repo = ReservasRepositorio(db)
    nueva_reserva = repo.guardar_reserva(
        evento_id, reserva.cliente_email, reserva.zona, reserva.cantidad
    )
    return {"mensaje": "Reserva creada con exito", "reserva_id": nueva_reserva.id}


@app.get("/reservas/{evento_id}/resumen", status_code=200)
def obtener_resumen(evento_id: str, db: Session = Depends(get_db)) -> dict[str, str | int]:
    repo = ReservasRepositorio(db)
    total_recaudado = repo.calcular_total_evento(evento_id)
    return {"evento_id": evento_id, "total_recaudado": total_recaudado}
