import socketio
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

# إعداد السيرفر لنظام الـ ASGI
sio = socketio.AsyncServer(async_mode='asgi', cors_allowed_origins='*')
app = FastAPI()
socket_app = socketio.ASGIApp(sio, app)

@app.get("/admin")
async def admin_panel():
    html_content = """
    <html>
        <head>
            <title>Dragon System - Render</title>
            <style>
                body {
                    background-color: black;
                    color: #00ff00;
                    font-family: 'Courier New', monospace;
                    display: flex;
                    flex-direction: column;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    margin: 0;
                    transition: background-color 15s ease;
                }
                h1 { font-size: 50px; text-shadow: 0 0 20px #00ff00; }
                .status { border: 2px solid #00ff00; padding: 15px; font-weight: bold; }
            </style>
            <script>
                const colors = ["#001100", "#000033", "#220022", "#111100", "#002222"];
                let i = 0;
                setInterval(() => {
                    document.body.style.backgroundColor = colors[i];
                    i = (i + 1) % colors.length;
                }, 15000);
            </script>
        </head>
        <body>
            <h1>DRAGON SYSTEM</h1>
            <div class="status">SERVER STATUS: LIVE ON RENDER</div>
            <p>CYBERPUNK MODE ACTIVATED</p>
        </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@sio.on('send_msg')
async def handle_msg(sid, data):
    await sio.emit('new_msg', data)