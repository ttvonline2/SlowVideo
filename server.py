"""Local server cho công cụ đo khoảng cách frame video.
Chạy:  python server.py   (hoặc gõ: vd)
- Nếu server này đã chạy sẵn -> chỉ mở trình duyệt.
- Nếu cổng bị app khác chiếm -> tự chuyển sang cổng kế tiếp.
"""
import http.server, socketserver, webbrowser, os, urllib.request

os.chdir(os.path.dirname(os.path.abspath(__file__)))
MARK = b"<title>Frame Timer</title>"

class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".mp4": "video/mp4", ".webm": "video/webm", ".mov": "video/mp4", ".mkv": "video/webm"}
    def log_message(self, *a):  # pythonw không có console
        pass

def is_ours(port):
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/index.html", timeout=1) as r:
            return MARK in r.read()
    except Exception:
        return False

for port in range(8000, 8020):
    if is_ours(port):
        webbrowser.open(f"http://localhost:{port}/index.html")
        raise SystemExit
    try:
        httpd = socketserver.ThreadingTCPServer(("127.0.0.1", port), Handler)
        break
    except OSError:
        continue
else:
    raise SystemExit("Không tìm được cổng trống (8000-8019)")

url = f"http://localhost:{port}/index.html"
print("Đang chạy:", url, "(Ctrl+C để dừng)")
webbrowser.open(url)
with httpd:
    httpd.serve_forever()
