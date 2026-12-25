import asyncio, json
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from TikTokLive import TikTokLiveClient
from TikTokLive.events import CommentEvent, ConnectEvent, DisconnectEvent

app = FastAPI()
client = None
client_task = None
listeners = set()
loop = None

class ConnectBody(BaseModel):
    username: str

async def broadcast(payload):
    data = json.dumps(payload, ensure_ascii=False)
    for queue in list(listeners):
        await queue.put(data)

@app.get("/", response_class=HTMLResponse)
async def home():
    with open("index.html", encoding="utf-8") as f:
        return f.read()

@app.post("/connect")
async def connect(body: ConnectBody):
    global client, client_task, loop
    username = body.username.strip().lstrip("@")
    if not username:
        return {"error": "Thiếu tên tài khoản"}
    if client and client_task and not client_task.done():
        await client.disconnect()
    loop = asyncio.get_running_loop()
    client = TikTokLiveClient(unique_id=username)

    @client.on(ConnectEvent)
    async def on_connect(event):
        await broadcast({"type":"status","message":f"Đã kết nối LIVE @{username}"})

    @client.on(CommentEvent)
    async def on_comment(event):
        await broadcast({"type":"comment","nickname":event.user.nickname,"comment":event.comment})

    @client.on(DisconnectEvent)
    async def on_disconnect(event):
        await broadcast({"type":"status","message":"Livestream đã ngắt kết nối"})

    async def runner():
        try:
            await client.start()
        except Exception as exc:
            await broadcast({"type":"status","message":f"Lỗi kết nối: {str(exc)[:180]}"})
    client_task = asyncio.create_task(runner())
    return {"ok": True, "username": username}

@app.get("/events")
async def events(request: Request):
    queue = asyncio.Queue()
    listeners.add(queue)
    async def stream():
        try:
            while True:
                if await request.is_disconnected():
                    break
                try:
                    data = await asyncio.wait_for(queue.get(), timeout=15)
                    yield f"data: {data}\n\n"
                except asyncio.TimeoutError:
                    yield ": keep-alive\n\n"
        finally:
            listeners.discard(queue)
    return StreamingResponse(stream(), media_type="text/event-stream",
        headers={"Cache-Control":"no-cache","X-Accel-Buffering":"no"})

@app.post("/disconnect")
async def disconnect():
    global client, client_task
    if client:
        try:
            await client.disconnect()
        except Exception:
            pass
    if client_task and not client_task.done():
        client_task.cancel()
    client = None
    client_task = None
    return {"ok": True}
