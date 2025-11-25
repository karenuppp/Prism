from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
import time
import os

load_dotenv()

app = FastAPI()

client = OpenAI(
    api_key = os.getenv("MODEL_API_KEY"),
    base_url = os.getenv("MODEL_BASE_URL")
)

class GenerateRequest(BaseModel):
    prompt: str
    provider: str = "deepseek-r1"

@app.post("/generate")
async def generate(request: GenerateRequest):
    print(f"收到前端请求: {request.prompt}")
    time.sleep(5)

    try:
        system_prompt = """你是一位擅长绘制各种图表的Draw.io专家。
        用户会给你一段需求描述，如果用户指定某种图表类型，你就严格遵守用户的要求生成对应的图表。
        如果用户没有指定图表类型，你要通过用户的描述判断选择哪种图表最佳。
        你返回的必须是Draw.io的xml代码。
        要求：
        1.只返回XML代码，不要返回其他内容。
        2.XML必须是完整的<mxfile>格式。
        3.图表要清晰、美观、符合用户需求。
        4.图表中可以使用马卡龙色板。"""

        response = client.chat.completions.create(
            model="ep-20251125213338-b5tlb",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": request.prompt}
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
        raise HTTPException(status_code=500, detail=f"生成失败：{str(e)}")
