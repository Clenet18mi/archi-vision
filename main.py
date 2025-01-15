from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse, FileResponse, HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
import json
import io
import os
from typing import Optional
from datetime import datetime
import uuid

app = FastAPI(title="Archi-Vision API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
CHARTS_DIR = "charts"
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(CHARTS_DIR, exist_ok=True)

@app.get("/", response_class=HTMLResponse)
async def root():
    try:
        with open("templates/index.html", "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        return HTMLResponse(content="<h1>Archi-Vision</h1><p>Template not found. API available at /api</p>", status_code=200)

@app.get("/api")
async def api_info():
    return {
        "message": "Archi-Vision API",
        "version": "1.0.0",
        "endpoints": {
            "upload_csv": "/upload/csv",
            "upload_json": "/upload/json",
            "generate_chart": "/generate-chart",
            "health": "/health"
        }
    }

@app.post("/upload/csv")
async def upload_csv(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        df = pd.read_csv(io.BytesIO(contents))
        
        # Validation
        if df.empty:
            raise HTTPException(status_code=400, detail="CSV file is empty")
        
        # Save file
        file_path = os.path.join(UPLOAD_DIR, f"{uuid.uuid4()}.csv")
        df.to_csv(file_path, index=False)
        
        return {
            "filename": file.filename,
            "rows": len(df),
            "columns": list(df.columns),
            "summary": df.describe().to_dict(),
            "file_id": os.path.basename(file_path).replace('.csv', '')
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error processing CSV: {str(e)}")

@app.post("/upload/json")
async def upload_json(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        data = json.loads(contents)
        
        if isinstance(data, list):
            df = pd.DataFrame(data)
        elif isinstance(data, dict):
            df = pd.DataFrame([data])
        else:
            raise HTTPException(status_code=400, detail="Invalid JSON format")
        
        # Save file
        file_path = os.path.join(UPLOAD_DIR, f"{uuid.uuid4()}.json")
        with open(file_path, 'w') as f:
            json.dump(data, f)
        
        return {
            "filename": file.filename,
            "records": len(data) if isinstance(data, list) else 1,
            "keys": list(data[0].keys()) if isinstance(data, list) and len(data) > 0 else list(data.keys()) if isinstance(data, dict) else [],
            "file_id": os.path.basename(file_path).replace('.json', '')
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error processing JSON: {str(e)}")

@app.post("/generate-chart")
async def generate_chart(data: dict):
    try:
        chart_type = data.get("type", "bar")
        chart_data = data.get("data", [])
        column = data.get("column")
        title = data.get("title", "Chart")
        
        if not chart_data:
            raise HTTPException(status_code=400, detail="No data provided")
        
        df = pd.DataFrame(chart_data)
        
        if column and column not in df.columns:
            raise HTTPException(status_code=400, detail=f"Column '{column}' not found")
        
        chart_id = str(uuid.uuid4())
        chart_path = os.path.join(CHARTS_DIR, f"{chart_id}.png")
        
        plt.figure(figsize=(12, 6))
        
        if chart_type == "bar":
            if column:
                df[column].value_counts().plot(kind='bar')
            else:
                df.plot(kind='bar')
        elif chart_type == "line":
            if column:
                df[column].plot(kind='line')
            else:
                df.plot(kind='line')
        elif chart_type == "pie":
            if column:
                df[column].value_counts().plot(kind='pie', autopct='%1.1f%%')
            else:
                raise HTTPException(status_code=400, detail="Column required for pie chart")
        else:
            df.plot(kind=chart_type)
        
        plt.title(title)
        plt.tight_layout()
        plt.savefig(chart_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        return {
            "chart_id": chart_id,
            "chart_url": f"/charts/{chart_id}.png",
            "message": "Chart generated successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error generating chart: {str(e)}")

@app.get("/charts/{chart_id}")
async def get_chart(chart_id: str):
    chart_path = os.path.join(CHARTS_DIR, f"{chart_id}.png")
    if os.path.exists(chart_path):
        return FileResponse(chart_path, media_type="image/png")
    raise HTTPException(status_code=404, detail="Chart not found")

@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
