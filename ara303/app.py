from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from pathlib import Path
from .engine import solve, ExpressionError

ROOT = Path(__file__).resolve().parent.parent
app = FastAPI(title="ARA 303 — Calculus Agent", version="1.0.0", description="Tutor simbólico de cálculo diferencial e integral")
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")

class SolveRequest(BaseModel):
    operation: str = Field(max_length=24)
    expression: str = Field(max_length=240)
    variable: str = Field(default="x", max_length=2)
    point: str = Field(default="0", max_length=80)

@app.get("/")
def home(): return FileResponse(ROOT / "static" / "index.html")

@app.get("/api/health")
def health(): return {"status":"ok","agent":"ARA 303","version":"1.0.0"}

@app.post("/api/solve")
def calculate(payload: SolveRequest):
    try: return solve(payload.operation, payload.expression, payload.variable, payload.point)
    except ExpressionError as exc:
        from fastapi import HTTPException
        raise HTTPException(status_code=422, detail=str(exc))
    except Exception:
        from fastapi import HTTPException
        raise HTTPException(status_code=422, detail="Não foi possível calcular esta expressão. Confira os valores e a notação.")
