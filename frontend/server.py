import json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


FRONTEND_DIR = Path(__file__).resolve().parent
PORT = 4200
API_BASE_URL = "http://127.0.0.1:8001"
JSON_MIME = "application/json"


class ReservasHandler(SimpleHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path.startswith("/api/"):
            self._proxy_api_request()
            return
        super().do_GET()

    def do_POST(self) -> None:
        if self.path.startswith("/api/"):
            self._proxy_api_request()
            return
        super().do_POST()

    def translate_path(self, path: str) -> str:
        requested = path.split("?", 1)[0].split("#", 1)[0]
        if requested in {"/", "/reservas", "/reservas/"}:
            return str(FRONTEND_DIR / "reservas.html")
        if requested == "/favicon.ico":
            return str(FRONTEND_DIR / "favicon.ico")
        return str(FRONTEND_DIR / requested.lstrip("/"))

    def _proxy_api_request(self) -> None:
        path_with_query = self.path
        forwarded_path = path_with_query.removeprefix("/api")
        target_url = f"{API_BASE_URL}{forwarded_path}"

        content_length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(content_length) if content_length > 0 else None

        request = Request(
            url=target_url,
            data=body,
            method=self.command,
            headers={
                "Content-Type": self.headers.get("Content-Type", JSON_MIME),
            },
        )

        try:
            with urlopen(request, timeout=15) as response:
                payload = response.read()
                self.send_response(response.status)
                self.send_header(
                    "Content-Type",
                    response.headers.get("Content-Type", JSON_MIME),
                )
                self.end_headers()
                self.wfile.write(payload)
        except HTTPError as error:
            payload = error.read()
            self.send_response(error.code)
            self.send_header(
                "Content-Type", error.headers.get("Content-Type", JSON_MIME)
            )
            self.end_headers()
            self.wfile.write(payload)
        except URLError:
            self.send_response(502)
            self.send_header("Content-Type", JSON_MIME)
            self.end_headers()
            self.wfile.write(
                json.dumps(
                    {"detail": "No fue posible conectar con el backend en puerto 8001"}
                ).encode("utf-8")
            )


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", PORT), ReservasHandler)
    print(f"Frontend disponible en http://localhost:{PORT}/reservas")
    server.serve_forever()
