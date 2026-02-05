from fastapi import FastAPI, Form, HTTPException, Request, Query
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from summary_agent import generate_summary
import os
import httpx

app = FastAPI()
templates = Jinja2Templates(directory="frontend")

@app.get('/')
def serve_frontend(request: Request):
    create_folders()
    return templates.TemplateResponse("index.html", {
        "request": request,
        "summary": None
    })

@app.post('/download-pdf/', response_class=HTMLResponse)
async def download_paper(request: Request, url: str = Form(...)):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url)
            response.raise_for_status()

            content_type = response.headers.get('content-type', '')
            if 'application/pdf' not in content_type:
                raise HTTPException(status_code=400, detail="URL does not point to a PDF")
            
            filename = url.split("/")[-1]
            if not filename.endswith(".pdf"):
                filename += ".pdf"
            filepath = os.path.join("./downloaded_papers", filename)

            with open(filepath, "wb") as f:
                f.write(response.content)

            print(f"Downloaded paper saved to: {filepath}")
            summary = generate_summary(filepath)
            
        return templates.TemplateResponse("index.html", {
        "request": request,
        "summary": summary
    })
    except Exception as e:
        print(f"Error downloading the paper: {e}")
        raise HTTPException(status_code=400, detail=str(e))


def create_folders():
    if not os.path.exists("./downloaded_papers"):
        os.makedirs("./downloaded_papers")

@app.on_event("startup")
async def startup_event():
    create_folders()