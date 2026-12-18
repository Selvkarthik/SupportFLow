from fastapi import FastAPI

app = FastAPI(
    title = "SupportFlow AI",
    description = "Multi-tenant AI support automation platform",
    version = '0.1.0'
)

@app.get('/health')
async def health_check():
    return {
        "status" : 'healthy',
        "service" : "supportflow-ai"
    }