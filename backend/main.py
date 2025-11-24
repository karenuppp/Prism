from fastapi import FastAPI
from pydantic import BaseModel
import time

app = FastAPI()

class GenerateRequest(BaseModel):
    prompt: str
    provider: str = "deepseek-r1"

@app.post("/generate")
async def generate(request: GenerateRequest):
    print(f"收到前端请求: {request.prompt}")
    time.sleep(5)
    xml_code = ""

    return {"xml_code": xml_code}
