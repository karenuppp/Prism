from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
import time
import os
from prompts import SYSTEM_PROMPT, OPTIMIZE_PROMPT

load_dotenv()

app = FastAPI()

client = OpenAI(
    api_key = os.getenv("MODEL_API_KEY"),
    base_url = os.getenv("MODEL_BASE_URL")
)

class GenerateRequest(BaseModel):
    prompt: str
    current_xml: str = None
    provider: str = "deepseek-r1"

@app.post("/generate")
async def generate(request: GenerateRequest):
    print(f"收到前端请求: {request.prompt}")
    time.sleep(5)

    try:
        system_prompt = SYSTEM_PROMPT

        if request.current_xml:
            system_prompt += OPTIMIZE_PROMPT
            user_content = f"现有XML代码：\n{request.current_xml}\n\n优化需求：{request.prompt}"
        else:
            user_content = request.prompt

        response = client.chat.completions.create(
            model="ep-20251125213338-b5tlb",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            temperature=0.7,
            max_tokens=4000
        )

        xml_code = response.choices[0].message.content.strip()

        if not xml_code.startswith("<mxfile"):
            if "<mxfile" in xml_code:
                xml_code = xml_code[xml_code.index("<mxfile"):]
                if "```" in xml_code:
                    xml_code = xml_code.split("```")[0]
            else:
                raise HTTPException(status_code=400, detail="生成的XML代码格式不正确")
        return {"xml_code": xml_code}
    
    except Exception as e:
        print(f"错误：{str(e)}")
        raise HTTPException(status_code=500, detail=f"生成失败，报错：{str(e)}")
