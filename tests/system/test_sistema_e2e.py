import os

import httpx

API_BASE_URL = os.getenv("API_SYSTEM_BASE_URL", "http://localhost:8001")


def test_flujo_sistema_calcula_total_recaudado() -> None:
    evento_id = "sistema-evento-xyz"
    payload = {"cliente_email": "sistema@correo.com", "zona": "General", "cantidad": 3}

    with httpx.Client(base_url=API_BASE_URL, timeout=15.0) as client:
        post_response = client.post(f"/reservas/{evento_id}", json=payload)
        assert post_response.status_code == 201

        resumen_response = client.get(f"/reservas/{evento_id}/resumen")
        assert resumen_response.status_code == 200

    data = resumen_response.json()
    assert data["total_recaudado"] == 150000
