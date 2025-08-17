from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return '<h1>Flask 서버가 작동합니다!</h1>'

if __name__ == '__main__':
    print("서버를 시작합니다...")
    print("브라우저에서 http://localhost:8080 으로 접속하세요.")
    app.run(host='0.0.0.0', port=8080, debug=False)