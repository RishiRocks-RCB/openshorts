"""Lightweight FastAPI app for Render free tier - minimal dependencies."""
import os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="OpenShorts")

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
    """Professional landing page."""
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>OpenShorts - AI Clip Generator</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body {
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", sans-serif;
                background: #0b0d12;
                color: #d4d5d8;
                line-height: 1.65;
            }
            header {
                display: flex;
                justify-content: space-between;
                align-items: center;
                padding: 1.5rem 2rem;
                border-bottom: 1px solid rgba(255,255,255,0.08);
                max-width: 100%;
            }
            .logo {
                font-size: 1.5rem;
                font-weight: 700;
                color: #fff;
            }
            nav a {
                margin-left: 2rem;
                color: #d4d5d8;
                text-decoration: none;
                font-size: 0.95rem;
            }
            nav a:hover { color: #fff; }
            .hero {
                max-width: 1000px;
                margin: 0 auto;
                padding: 4rem 2rem;
                text-align: center;
            }
            .hero h1 {
                font-size: clamp(2rem, 5vw, 3.5rem);
                margin-bottom: 1.5rem;
                color: #fff;
                font-weight: 400;
                letter-spacing: -0.03em;
                line-height: 1.1;
            }
            .hero p {
                font-size: 1.1rem;
                max-width: 600px;
                margin: 0 auto 2rem;
                color: #d4d5d8;
            }
            .cta-buttons {
                display: flex;
                gap: 1rem;
                justify-content: center;
                margin-bottom: 3rem;
                flex-wrap: wrap;
            }
            .btn {
                padding: 12px 24px;
                border-radius: 6px;
                font-size: 1rem;
                font-weight: 500;
                text-decoration: none;
                border: 1px solid;
                transition: all 0.2s;
                cursor: pointer;
            }
            .btn-primary {
                background: #0ea5e9;
                color: #fff;
                border-color: #0ea5e9;
            }
            .btn-primary:hover {
                background: #0284c7;
                border-color: #0284c7;
            }
            .btn-secondary {
                background: transparent;
                color: #d4d5d8;
                border-color: #444;
            }
            .btn-secondary:hover {
                background: rgba(255,255,255,0.05);
                border-color: #666;
            }
            .features {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 2rem;
                margin: 4rem 0;
                padding: 0 2rem;
            }
            .feature {
                padding: 1.5rem;
                border: 1px solid rgba(255,255,255,0.08);
                border-radius: 8px;
                background: rgba(255,255,255,0.02);
                text-align: left;
            }
            .feature h3 {
                color: #fff;
                margin-bottom: 0.5rem;
                font-size: 1.1rem;
                font-weight: 500;
            }
            .feature p {
                color: #999;
                font-size: 0.95rem;
            }
            .pricing {
                margin: 4rem 0;
                padding: 0 2rem;
            }
            .pricing h2 {
                text-align: center;
                margin-bottom: 2rem;
                color: #fff;
            }
            .pricing-cards {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
                gap: 1.5rem;
                max-width: 1000px;
                margin: 0 auto;
            }
            .pricing-card {
                padding: 2rem;
                border: 1px solid rgba(255,255,255,0.08);
                border-radius: 8px;
                background: rgba(255,255,255,0.02);
                text-align: center;
            }
            .pricing-card h3 {
                color: #fff;
                margin-bottom: 0.5rem;
            }
            .pricing-card .price {
                font-size: 2rem;
                color: #0ea5e9;
                font-weight: 700;
                margin: 1rem 0;
            }
            .pricing-card ul {
                list-style: none;
                text-align: left;
                margin: 1.5rem 0;
                font-size: 0.9rem;
            }
            .pricing-card li {
                padding: 0.5rem 0;
                color: #999;
            }
            .pricing-card li:before {
                content: "✓ ";
                color: #0ea5e9;
                font-weight: 700;
                margin-right: 0.5rem;
            }
            footer {
                text-align: center;
                padding: 2rem;
                border-top: 1px solid rgba(255,255,255,0.08);
                color: #666;
                font-size: 0.9rem;
                margin-top: 4rem;
            }
            .badge {
                display: inline-block;
                padding: 0.25rem 0.75rem;
                background: rgba(14, 165, 233, 0.15);
                color: #0ea5e9;
                border-radius: 20px;
                font-size: 0.75rem;
                font-weight: 700;
                letter-spacing: 0.1em;
                text-transform: uppercase;
                margin-bottom: 1rem;
            }
        </style>
    </head>
    <body>
        <header>
            <div class="logo">🎬 OpenShorts</div>
            <nav>
                <a href="/docs">API Docs</a>
                <a href="https://github.com/mutonby/openshorts" target="_blank">GitHub</a>
            </nav>
        </header>

        <section class="hero">
            <div class="badge">AI CLIP GENERATOR • CLOUD OR SELF-HOSTED</div>
            <h1>The free open source AI clip generator, built to clip what people actually watch.</h1>
            <p>Turn long videos into viral 9:16 shorts for TikTok, Instagram Reels and YouTube Shorts. Run online or self-hosted with Docker.</p>
            
            <div class="cta-buttons">
                <a href="/docs" class="btn btn-primary">Try the API</a>
                <a href="https://github.com/mutonby/openshorts" class="btn btn-secondary" target="_blank">View on GitHub</a>
            </div>
        </section>

        <section class="features">
            <div class="feature">
                <h3>🤖 AI Viral Moment Detection</h3>
                <p>Google Gemini identifies the strongest 3-15 moments from your video automatically.</p>
            </div>
            <div class="feature">
                <h3>📱 Smart Vertical Cropping</h3>
                <p>MediaPipe face tracking with YOLOv8 fallback, automatically reframes to 9:16 format.</p>
            </div>
            <div class="feature">
                <h3>📝 Auto Subtitles</h3>
                <p>Word-level automatic subtitle generation with faster-whisper and FFmpeg rendering.</p>
            </div>
            <div class="feature">
                <h3>🌍 AI Voice Dubbing</h3>
                <p>ElevenLabs integration for translation into 30+ languages with voice preservation.</p>
            </div>
            <div class="feature">
                <h3>🎥 Hook Overlays</h3>
                <p>AI-written hook text overlays that grab viewers in the first seconds.</p>
            </div>
            <div class="feature">
                <h3>⚡ Lightning Fast</h3>
                <p>Process an 8-minute video in 50 seconds on GPU cloud infrastructure.</p>
            </div>
        </section>

        <section class="pricing">
            <h2>Simple Pricing</h2>
            <div class="pricing-cards">
                <div class="pricing-card">
                    <h3>Self-Hosted</h3>
                    <div class="price">$0</div>
                    <p>Open source, MIT licensed</p>
                    <ul>
                        <li>Free forever</li>
                        <li>No watermark</li>
                        <li>Unlimited processing</li>
                        <li>Run on your machine</li>
                        <li>Bring your own API keys</li>
                    </ul>
                    <a href="https://github.com/mutonby/openshorts" class="btn btn-secondary" target="_blank">Get Started</a>
                </div>
                <div class="pricing-card">
                    <h3>Cloud Starter</h3>
                    <div class="price">$12<span style="font-size:1rem;color:#999">/mo</span></div>
                    <p>Hosted with GPU acceleration</p>
                    <ul>
                        <li>100 min/month</li>
                        <li>No watermark</li>
                        <li>Auto social posting</li>
                        <li>Webhook support</li>
                        <li>API access</li>
                    </ul>
                    <a href="https://app.openshorts.app" class="btn btn-primary">Sign Up</a>
                </div>
                <div class="pricing-card">
                    <h3>Cloud Pro</h3>
                    <div class="price">$59<span style="font-size:1rem;color:#999">/mo</span></div>
                    <p>Scale your clipping</p>
                    <ul>
                        <li>500 min/month</li>
                        <li>No watermark</li>
                        <li>Priority support</li>
                        <li>Custom workflows</li>
                        <li>Bulk discounts</li>
                    </ul>
                    <a href="https://app.openshorts.app" class="btn btn-primary">Sign Up</a>
                </div>
            </div>
        </section>

        <footer>
            <p>&copy; 2024 OpenShorts. Open source under MIT license. <a href="https://github.com/mutonby/openshorts" style="color:#0ea5e9" target="_blank">View on GitHub</a></p>
        </footer>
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
        "message": "OpenShorts API is running"
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)

