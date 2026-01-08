from flask import Flask, render_template, request, session
from flask_socketio import SocketIO, emit


app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
socketio = SocketIO(app)

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def handle_connect():
    print(f'User connected.', request.sid)
    emit("user_connected", broadcast=True)

# 3. skapa en event handler för att ta emot meddelanden från klienten
# och skickar meddelandet till alla anslutna klienter. Använd event-namnet 'send_message'
# och skicka meddelandet vidare med event-namnet 'receive_message'.


# 6. skriv en event handler för att hantera frånkoppling av användare.
# Skriv ut ett meddelande i konsolen när en användare kopplar från.
# Använd event-namnet 'disconnect' för att hantera eventet.
# Använd event-namnet 'user_disconnect' för att skicka till alla andra anslutna klienter att en användare kopplades bort
if __name__ == '__main__':
    socketio.run(app, debug=True, port=5000)
