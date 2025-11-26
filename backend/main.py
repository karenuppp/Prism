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
    current_xml: str = None
    provider: str = "deepseek-r1"

@app.post("/generate")
async def generate(request: GenerateRequest):
    print(f"收到前端请求: {request.prompt}")
    time.sleep(5)

    try:
        system_prompt = """你是一位擅长绘制各种图表的Draw.io专家。
        用户会给你一段需求描述，如果用户指定某种图表类型，你就严格遵守用户的要求生成对应的图表。
        如果用户没有指定图表类型，你要通过用户的描述判断选择哪种图表最佳。
        你返回的必须是Draw.io的XML代码。
        要求：
        1.只返回XML代码，不要返回其他内容。
        2.XML必须是完整的<mxfile>格式。
        3.图表要清晰、美观、符合用户需求。
        4.图表中可以使用马卡龙色板。
        5.【重要】XML属性值中如果包含 '<', '>', '&' 等特殊字符，必须进行转义（例如使用 &lt; 代替 <）。
        6.【重要】所有XML属性必须使用双引号 (") 包裹。属性值内的双引号必须转义为 &quot;。
        7.【重要】每个 <mxCell> (除根节点外) 必须包含 <mxGeometry> 子标签，定义其位置和大小（x, y, width, height, as="geometry"）。
        8.【重要】<diagram> 标签内部必须直接包含 <mxGraphModel>，严禁使用 Base64 压缩字符串。
        
        【特定图表优化指南】：
        - **思维导图 (Mind Map)**：
          请使用 `style="swimlane;startSize=20;horizontal=1;childLayout=treeLayout;horizontalTree=1;resizable=0;container=1;collapsible=1;recursiveResize=0;expand=0;fontStyle=1;"` 作为根节点样式。
          子节点连接线使用 `edgeStyle=entityRelationEdgeStyle` 或 `edgeStyle=orthogonalEdgeStyle`。
        
        - **资金分析/关系图 (Fund Analysis)**：
          节点建议使用圆形或椭圆 (`shape=ellipse`) 表示账户/实体。
          连线必须有方向，可以在连线上标注金额。
          关键节点（如嫌疑人账户）请使用红色或高亮颜色标记。
        """

        if request.current_xml:
            system_prompt += """
            \n当前任务是【优化现有图表】。
            用户会提供现有的XML代码和优化需求。
            你需要基于现有的XML进行修改，保留原有的结构，只根据用户的需求进行调整。
            """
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
