from flask import Flask
from threading import Thread

app = Flask('')

@app.route('/')
def home():
    return "Web server đang chạy! Bot vẫn còn sống!"

def run():
    # Chạy web server trên port 8080
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    '''
    Hàm này tạo một luồng (thread) mới chạy song song với bot.
    Nó sẽ mở một trang web nhỏ. UptimeRobot sẽ "nhòm" vào trang web này mỗi 5 phút.
    '''
    t = Thread(target=run)
    t.start()
