from sqlalchemy import select

from src.database.models import ReservaDB


def test_crear_reserva_persistida_en_bd(client_con_bd, db_session):
    payload = {"cliente_email": "test@correo.com", "zona": "VIP", "cantidad": 2}

    response = client_con_bd.post("/reservas/concierto-2026", json=payload)

    assert response.status_code == 201

    reserva = db_session.scalar(
        select(ReservaDB).where(
            ReservaDB.evento_id == "concierto-2026",
            ReservaDB.cliente_email == payload["cliente_email"],
        )
    )
    assert reserva is not None and reserva.cliente_email == payload["cliente_email"]
