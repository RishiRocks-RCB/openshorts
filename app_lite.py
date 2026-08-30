"""Lightweight FastAPI app for Render free tier - minimal dependencies."""
import os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="OpenShorts Lite")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", response_class=HTMLResponse)
async def root():
    """Homepage with link to API documentation."""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>OpenShorts</title>
        <style>
            body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; 
                   max-width: 800px; margin: 0 auto; padding: 40px 20px; 
                   background: #f5f5f5; text-align: center; }
            h1 { color: #333; margin-bottom: 10px; }
            p { color: #666; font-size: 18px; line-height: 1.6; margin: 20px 0; }
            a { display: inline-block; margin: 20px 10px; padding: 12px 24px; 
                background: #007bff; color: white; text-decoration: none; 
                border-radius: 4px; font-weight: 500; }
            a:hover { background: #0056b3; }
            .info { background: white; padding: 20px; border-radius: 4px; margin-top: 30px; }
            code { background: #f0f0f0; padding: 2px 4px; border-radius: 3px; }
        </style>
    </head>
    <body>
        <h1>🎬 OpenShorts</h1>
        <p>AI-powered vertical video generator for TikTok, Instagram Reels, and YouTube Shorts</p>
        <p>Transform long videos into viral-ready clips automatically</p>
        <a href="/docs">📖 API Documentation (Swagger UI)</a>
        <a href="/redoc">📚 API Reference (ReDoc)</a>
        <div class="info">
            <h3>Getting Started</h3>
            <p>Upload a video or YouTube URL, and OpenShorts will automatically:</p>
            <ul style="text-align: left; display: inline-block;">
                <li>Transcribe audio with timestamps</li>
                <li>Detect viral moments using AI</li>
                <li>Extract and crop clips to 9:16 vertical format</li>
                <li>Add captions and effects</li>
                <li>Generate titles for social media</li>
            </ul>
            <p><strong>API Key Required:</strong> Set <code>X-Gemini-Key</code> header or <code>GEMINI_API_KEY</code> env var</p>
        </div>
    </body>
    </html>
    """

@app.get("/health")
async def health():
    """Health check."""
    return {"status": "ok"}

@app.get("/api/config")
async def get_config():
    """Config endpoint."""
    return {
        "status": "ok",
        "message": "OpenShorts API is running in lightweight mode. Full ML features require additional packages."
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)
