from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from config import Config
from devices import Devices

cfg = Config()
devices = Devices(cfg.TAPO)
app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
#end

@app.get("/status")
async def api_status():
    await devices.refresh_data()

    device_list = []
    for id, config in enumerate(devices.config_list):
        status = devices.status_list[id]
        device_list.append({ "ip": config.ip, "device_on": status.device_on, "power": str(status.power), "rssi": str(status.rssi) })

    return device_list
#end

@app.post("/control")
async def control_webplug(request: Request):
    """Control a web plug device by performing the specified action."""
    data = await request.json()
    device_index = data.get("device_index")
    action = data.get("action")

    print(f"Device {device_index} action: {action}")
    await devices.control(device_index, action)
#end
