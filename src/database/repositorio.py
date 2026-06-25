from sqlalchemy import func, select
from sqlalchemy.orm import Session

from src.database.models import ReservaDB

PRECIOS_POR_ZONA = {"VIP": 150000, "General": 50000}


class ReservasRepositorio:
    def __init__(self, db: Session) -> None:
        self.db = db

    def guardar_reserva(
        self, evento_id: str, cliente_email: str, zona: str, cantidad: int
    ) -> ReservaDB:
        reserva = ReservaDB(
            evento_id=evento_id,
            cliente_email=cliente_email,
            zona=zona,
            cantidad=cantidad,
        )
        self.db.add(reserva)
        self.db.commit()
        self.db.refresh(reserva)
        return reserva

    def calcular_total_evento(self, evento_id: str) -> int:
        total = 0
        for zona, precio in PRECIOS_POR_ZONA.items():
            stmt = select(func.coalesce(func.sum(ReservaDB.cantidad), 0)).where(
                ReservaDB.evento_id == evento_id, ReservaDB.zona == zona
            )
            cantidad = self.db.scalar(stmt) or 0
            total += int(cantidad) * precio
        return total
