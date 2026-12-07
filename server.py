"""Сервер для презентації міжнародної олімпіади №13 «Голий король». Залежностей немає, потрібен лише Python 3.
Запуск: python server.py   (або подвійний клік на start.bat / start.command)
Порт можна змінити: python server.py 9000"""
import http.server, socketserver, sys, os, socket, webbrowser, threading
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.environ.get("PORT", "8080"))
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "site"))

class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache"); super().end_headers()

def lan_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.connect(("8.8.8.8", 80)); ip = s.getsockname()[0]; s.close(); return ip
    except Exception: return "localhost"

socketserver.TCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(("0.0.0.0", PORT), H) as srv:
    print(f"\n  Голий король працює:\n    у вас:           http://localhost:{PORT}\n    в одній Wi-Fi:   http://{lan_ip()}:{PORT}\n  Зупинити: Ctrl+C\n")
    if not os.environ.get("NO_BROWSER"):
        threading.Timer(0.8, lambda: webbrowser.open(f"http://localhost:{PORT}")).start()
    try: srv.serve_forever()
    except KeyboardInterrupt: pass
