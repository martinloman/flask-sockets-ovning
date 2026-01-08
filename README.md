(# Flask Sockets — Exercise)

This small exercise implements a simple Flask + Socket.IO chat skeleton. The goal is for the student to finish the missing parts so the app broadcasts messages and notifies other users when someone connects or disconnects.

## Goal
- Implement server-side socket event handlers in `app.py`.
- Implement client-side socket behaviour in `templates/index.html` so messages and connect/disconnect notices appear in the page.

## Prerequisites
- Python 3.8 or newer
- `pip` available
- (Optional) a virtual environment tool such as `venv` or `virtualenv`

## Setup
1. Clone the repository and navigate into it:

```bash
git clone <repository-url>
cd <repository-directory>
```

2. Install requirements:

```bash
pip install -r requirements.txt
```

## Run the app
Start the server with:

```bash
python app.py
```

The app runs on port 5000 by default. Open `http://localhost:5000` in your browser.

## What you need to implement
The code already contains helpful comments marking the missing parts. Implement the following items:

Server-side (`app.py`):

1. Add an event handler for event name `send_message` that receives a message from a client and broadcasts it to all connected clients using event name `receive_message`.

	- Handler signature example:

	  ```py
	  @socketio.on('send_message')
	  def handle_send_message(data):
			# data is expected to contain the message text
			emit('receive_message', data, broadcast=True)
	  ```

2. Add a `disconnect` handler that logs the disconnect (server console) and emits a `user_disconnect` event to other clients.

	- Example behaviour: when a client disconnects, call `emit('user_disconnect', broadcast=True)` so other clients are notified.

Client-side (`templates/index.html`):

1. Update the `user_connected` handler so that it writes "Another user connected!" into the page inside the `div` with id `messages` instead of logging to the console.

2. Send messages to the server when the user clicks the Send button by emitting `send_message` with the message payload.

	- For example: `socket.emit('send_message', { text: message })`.

3. Add a handler for `receive_message` that appends the incoming message into the `messages` div.

4. Add a handler for `user_disconnect` that appends "A user disconnected!" into the `messages` div.

Hints:
- Keep the payload simple (e.g. an object with a `text` field) and consistently use the same shape on server and client.
- Use `messagesDiv.innerHTML += '<p>...</p>'` or DOM methods to append messages.

## How to verify your solution
1. Run the server: `python app.py`.
2. Open `http://localhost:5000` in two separate browser windows or tabs.
3. In one tab, send a message. The message should appear in both tabs.
4. When a new tab connects, both other tabs should show "Another user connected!".
5. When a tab is closed, the remaining tab(s) should show "A user disconnected!".

## Extra/bonus ideas
- Add usernames and show "Alice: hello" style messages.
- Add timestamps for each message.
- Prevent empty messages from being sent.

## Learning outcomes
- Understand how to wire Socket.IO events between client and server.
- Practice event naming and broadcasting.
- Manipulate the DOM to display real-time updates.

If you want, I can implement the missing handlers for you or provide a minimal patch showing the exact changes. Ask if you'd like that.

