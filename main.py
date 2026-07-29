from http.server import SimpleHTTPRequestHandler, HTTPServer

HOST = "localhost"
PORT = 8081


class MyServer(SimpleHTTPRequestHandler):

    def do_GET(self):
        try:
            if self.path == "/":
                with open("templates/main.html", encoding="utf-8") as file:
                    data = file.read()
            elif self.path == "/catalog/":
                with open("templates/catalog.html", encoding="utf-8") as file:
                    data = file.read()
            elif self.path == "/contacts/":
                with open("templates/contacts.html", encoding="utf-8") as file:
                    data = file.read()
            elif self.path == "/category/":
                with open("templates/category.html", encoding="utf-8") as file:
                    data = file.read()
            else:
                self.send_error(404)
                return
        except OSError:
            self.send_error(500)
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(data.encode("utf-8"))

    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        raw_data = self.rfile.read(content_length).decode("utf-8")

        print("Получены данные:", raw_data)

        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write("Данные получены".encode("utf-8"))


if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), MyServer)

    print(f"Сервер запущен: http://{HOST}:{PORT}")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nСервер остановлен")
    finally:
        server.server_close()
