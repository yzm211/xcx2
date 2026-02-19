from fastapi import FastAPI, Request, UploadFile
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.templating import Jinja2Templates
import json

app = FastAPI()
templates = Jinja2Templates(directory="templates")

qa_data = []


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "qa_data": qa_data,
        "msg": None
    })


@app.post("/upload", response_class=HTMLResponse)
async def upload_json(request: Request, file: UploadFile):
    global qa_data
    content = await file.read()
    qa_data = json.loads(content.decode("utf-8"))
    return templates.TemplateResponse("index.html", {
        "request": request,
        "qa_data": qa_data,
        "msg": f"已导入 {len(qa_data)} 道题"
    })


@app.get("/export")
async def export_json():
    file_path = "题库导出.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(qa_data, f, ensure_ascii=False, indent=2)
    return FileResponse(file_path, filename="题库导出.json")


@app.get("/clear", response_class=HTMLResponse)
async def clear_data(request: Request):
    global qa_data
    qa_data = []
    return templates.TemplateResponse("index.html", {
        "request": request,
        "qa_data": qa_data,
        "msg": "已清空题库"
    })
