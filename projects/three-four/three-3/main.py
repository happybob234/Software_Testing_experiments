from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="情感分析微服务", version="1.0.0")


class AnalyzeRequest(BaseModel):
    text: str


class AnalyzeResponse(BaseModel):
    sentiment: str
    confidence: float


def analyze_sentiment(text: str) -> AnalyzeResponse:
    if not text or not text.strip():
        raise HTTPException(status_code=400, detail="文本不能为空")

    text_lower = text.lower().strip()

    positive_words = {'好', '优秀', '很棒', '完美', '喜欢', '爱', '开心', '高兴', '满意', '棒', '赞'}
    negative_words = {'差', '糟糕', '烂', '讨厌', '恨', '伤心', '难过', '失望', '垃圾', '差劲'}

    positive_count = sum(1 for word in positive_words if word in text_lower)
    negative_count = sum(1 for word in negative_words if word in text_lower)

    if positive_count > negative_count:
        confidence = min(0.9, 0.5 + positive_count * 0.1)
        return AnalyzeResponse(sentiment="positive", confidence=confidence)
    elif negative_count > positive_count:
        confidence = min(0.9, 0.5 + negative_count * 0.1)
        return AnalyzeResponse(sentiment="negative", confidence=confidence)
    else:
        return AnalyzeResponse(sentiment="neutral", confidence=0.5)


@app.post("/analyze", response_model=AnalyzeResponse)
async def analyze_text(request: AnalyzeRequest):
    return analyze_sentiment(request.text)


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)