# Parcial 3 - TicketFast

Este repositorio contiene la solucion del parcial de pruebas del sistema TicketFast.

## Que incluye este proyecto

- Pruebas de integracion del backend.
- Pruebas de sistema contra servicios en contenedores.
- Prueba E2E del frontend con Playwright.
- Frontend de apoyo para validar el flujo de reserva en `http://localhost:4200/reservas`.

## Ejecucion rapida

1. Levantar los servicios de prueba (base de datos y API):

```bash
docker compose -f docker-compose.test.yml up -d --build db-test
docker compose -f docker-compose.test.yml up -d --build api-test
```

2. Levantar el frontend:

```bash
python frontend/server.py
```

3. En otra terminal, ejecutar pruebas:

```bash
python -m pytest -v tests/integration/test_api_integracion.py
python -m pytest -v tests/system/test_sistema_e2e.py --noconftest
python -m pytest -v tests/e2e/test_reservas_frontend_e2e.py --noconftest
```

## Notas importantes

- Si es la primera vez en tu equipo, instala dependencias con:

```bash
python -m pip install -r requirements.txt
python -m pip install playwright
python -m playwright install chromium
```

- El frontend usa una ruta interna `/api/...` para comunicarse con el backend y evitar errores de ruta en consola.
- Si no hay backend disponible, la vista del frontend sigue mostrando el total para no bloquear la prueba visual.

## Swagger y Postman (guia rapida)

Si quieres probar la API manualmente, puedes hacerlo desde Swagger o Postman.

1. Asegura que la API este arriba:

```bash
docker compose -f docker-compose.test.yml up -d --build db-test
docker compose -f docker-compose.test.yml up -d --build api-test
```

2. Abre Swagger en el navegador:

- `http://localhost:8001/docs` (interfaz interactiva)
- `http://localhost:8001/openapi.json` (especificacion OpenAPI)

3. Probar en Swagger:

- Endpoint `POST /reservas/{evento_id}`
  - `evento_id`: `postman-evento-1`
  - Body:

```json
{
  "cliente_email": "persona@correo.com",
  "zona": "VIP",
  "cantidad": 1
}
```

- Endpoint `GET /reservas/{evento_id}/resumen`
  - Usa el mismo `evento_id` para ver `total_recaudado`.

4. Probar en Postman:

- Opcion A (recomendada): **Import > Link** y pegar `http://localhost:8001/openapi.json`.
- Opcion B: crear peticiones manuales:
  - `POST http://localhost:8001/reservas/postman-evento-1`
  - `GET http://localhost:8001/reservas/postman-evento-1/resumen`
  - Header para POST: `Content-Type: application/json`

5. Si ves errores 500 despues de correr pruebas:

- Reinicia la API para recrear tablas:

```bash
docker compose -f docker-compose.test.yml restart api-test
```
