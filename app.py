import logging
from flask import Flask, render_template
from flask_socketio import SocketIO, emit, join_room, leave_room

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')

# 關閉存取日誌，不記錄 IP
log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('join')
def on_join(data):
    """加入指定房間（若原本在舊房間則先離開）"""
    old_room = data.get('old_room')
    new_room = data.get('room')
    if old_room:
        leave_room(old_room)
    if new_room:
        join_room(new_room)
        emit('system_msg', {'msg': f'已進入房間：{new_room}'})

@socketio.on('send_ciphertext')
def handle_ciphertext(data):
    """僅將密文、IV 與銷毀秒數轉發給同房間的成員"""
    room = data.get('room')
    ciphertext = data.get('ciphertext')
    iv = data.get('iv')
    ttl = data.get('ttl', 0)  # 閱後即焚秒數（0 代表不銷毀）

    if room and ciphertext and iv:
        emit('receive_ciphertext', {
            'ciphertext': ciphertext,
            'iv': iv,
            'ttl': ttl
        }, to=room)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000)
