import httpx

async def generate_summary(text: str) -> str:
    try:
        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "llama3",
                    "prompt": f"Write a short summary for this book:\n{text}",
                    "stream": False
                }
            )
            return response.json()["response"]
    except Exception:
        return "Summary could not be generated"
