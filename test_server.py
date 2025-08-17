#!/usr/bin/env python3
import http.server
import socketserver

PORT = 8080

Handler = http.server.SimpleHTTPRequestHandler

print(f"테스트 서버를 {PORT}번 포트에서 시작합니다...")
print(f"브라우저에서 http://127.0.0.1:{PORT} 로 접속하세요.")

try:
    with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
        httpd.serve_forever()
except Exception as e:
    print(f"서버 시작 실패: {e}")