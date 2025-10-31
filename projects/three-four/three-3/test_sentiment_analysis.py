import pytest
import pytest_asyncio
from httpx import AsyncClient
from main import app, analyze_sentiment
from fastapi import HTTPException

@pytest.mark.asyncio
async def test_positive_sentiment(async_client: AsyncClient):
    response = await async_client.post("/analyze", json={"text": "这个产品非常好，我很喜欢！"})
    assert response.status_code == 200
    data = response.json()
    assert data["sentiment"] == "positive"
    assert 0.5 <= data["confidence"] <= 1.0

@pytest.mark.asyncio
async def test_strong_positive_sentiment(async_client: AsyncClient):
    response = await async_client.post("/analyze", json={"text": "太棒了！完美！非常满意！"})
    assert response.status_code == 200
    data = response.json()
    assert data["sentiment"] == "positive"
    assert data["confidence"] > 0.6

@pytest.mark.asyncio
async def test_negative_sentiment(async_client: AsyncClient):
    response = await async_client.post("/analyze", json={"text": "这个产品很糟糕，太差了"})
    assert response.status_code == 200
    data = response.json()
    assert data["sentiment"] == "negative"
    assert 0.5 <= data["confidence"] <= 1.0

@pytest.mark.asyncio
async def test_strong_negative_sentiment(async_client: AsyncClient):
    response = await async_client.post("/analyze", json={"text": "太烂了！垃圾！非常失望！"})
    assert response.status_code == 200
    data = response.json()
    assert data["sentiment"] == "negative"
    assert data["confidence"] > 0.6

@pytest.mark.asyncio
async def test_neutral_sentiment(async_client: AsyncClient):
    response = await async_client.post("/analyze", json={"text": "今天天气不错"})
    assert response.status_code == 200
    data = response.json()
    assert data["sentiment"] == "neutral"
    assert data["confidence"] == 0.5

@pytest.mark.asyncio
async def test_empty_text(async_client: AsyncClient):
    response = await async_client.post("/analyze", json={"text": ""})
    assert response.status_code == 400

@pytest.mark.asyncio
async def test_whitespace_text(async_client: AsyncClient):
    response = await async_client.post("/analyze", json={"text": "   "})
    assert response.status_code == 400

@pytest.mark.asyncio
async def test_missing_text_field(async_client: AsyncClient):
    response = await async_client.post("/analyze", json={})
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_health_check(async_client: AsyncClient):
    response = await async_client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"

@pytest.mark.parametrize("text,expected_sentiment", [
    ("我很开心", "positive"),
    ("我很难过", "negative"),
    ("普通的一天", "neutral"),
    ("这个电影很棒", "positive"),
    ("服务很差劲", "negative"),
])
@pytest.mark.asyncio
async def test_sentiment_parametrized(async_client: AsyncClient, text, expected_sentiment):
    response = await async_client.post("/analyze", json={"text": text})
    assert response.status_code == 200
    data = response.json()
    assert data["sentiment"] == expected_sentiment

def test_analyze_sentiment_function_positive():
    result = analyze_sentiment("这个很好")
    assert result.sentiment == "positive"
    assert result.confidence > 0.5

def test_analyze_sentiment_function_negative():
    result = analyze_sentiment("这个很糟糕")
    assert result.sentiment == "negative"
    assert result.confidence > 0.5

def test_analyze_sentiment_function_empty():
    with pytest.raises(HTTPException) as exc_info:
        analyze_sentiment("")
    assert exc_info.value.status_code == 400

class TestSentimentAnalysis:
    @pytest.mark.asyncio
    async def test_class_based_positive(self, async_client: AsyncClient):
        response = await async_client.post("/analyze", json={"text": "优秀的服务"})
        assert response.status_code == 200
        assert response.json()["sentiment"] == "positive"

    @pytest.mark.asyncio
    async def test_class_based_negative(self, async_client: AsyncClient):
        response = await async_client.post("/analyze", json={"text": "差劲的产品"})
        assert response.status_code == 200
        assert response.json()["sentiment"] == "negative"