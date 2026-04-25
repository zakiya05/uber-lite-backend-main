from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from core import models
from core.database import engine
from api import auth, driver, rider, trips 

app = FastAPI(title="Uber-Lite Backend")
models.Base.metadata.create_all(bind=engine)
# Include the routers
app.include_router(auth.router)
app.include_router(driver.router)
app.include_router(rider.router)
app.include_router(trips.router)

@app.get("/", response_class=HTMLResponse)
def read_root():
    """
    Returns an animated welcome page with a parallax city scene.
    """
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Uber-Lite Backend</title>
        <style>
            body {
                margin: 0;
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
                background: #f0f4f7;
                color: #333;
                text-align: center;
                overflow-x: hidden;
            }
            .welcome-container {
                background: white;
                padding: 2em;
                margin: 4em auto 2em auto;
                border-radius: 8px;
                box-shadow: 0 4px 12px rgba(0,0,0,0.1);
                display: inline-block;
                max-width: 600px;
                position: relative;
                z-index: 10;
            }
            h1 { color: #005A9C; }
            a { color: #007BFF; text-decoration: none; font-weight: bold; font-size: 1.2em; }
            a:hover { text-decoration: underline; }

            .scene {
                position: fixed;
                bottom: 0;
                left: 0;
                width: 100%;
                height: 40vh;
                background: linear-gradient(to top, #6c98c6, #a6c0d8);
                overflow: hidden;
            }
            .road {
                height: 10vh;
                background: #333;
                position: absolute;
                bottom: 0;
                left: 0;
                right: 0;
                border-top: 5px solid #555;
            }
            .road::after {
                content: '';
                position: absolute;
                top: 50%;
                left: 0;
                transform: translateY(-50%);
                width: 100%;
                height: 4px;
                background: repeating-linear-gradient(90deg, #fff, #fff 10px, transparent 10px, transparent 30px);
                animation: move-road 0.4s linear infinite;
            }

            .car {
                position: absolute;
                bottom: 6vh;
                left: 50%;
                transform: translateX(-50%);
                z-index: 5;
                animation: car-bounce 1s ease-in-out infinite;
            }
            .car-body { font-size: 5em; }

            .city {
                position: absolute;
                bottom: 10vh;
                left: 0;
                width: 200%;
                height: 25vh;
                background: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 150"><path d="M0 150 L0 100 L50 100 L50 50 L100 50 L100 150 Z M120 150 L120 80 L180 80 L180 150 Z M200 150 L200 60 L280 60 L280 120 L320 120 L320 60 L350 60 L350 150 Z M380 150 L380 90 L450 90 L450 150 Z M480 150 L480 40 L550 40 L550 150 Z M580 150 L580 110 L680 110 L680 150 Z M700 150 L700 70 L730 70 L730 40 L780 40 L780 150 Z M820 150 L820 95 L900 95 L900 150 Z M930 150 L930 85 L1000 85 L1000 150 Z" fill="%234a5c6c"/></svg>');
                background-repeat: repeat-x;
                animation: move-city 15s linear infinite;
            }

            /* --- THE FIX IS HERE --- */
            @keyframes move-road {
                from { background-position: -30px 0; }
                to { background-position: 0 0; }
            }
            @keyframes move-city {
                from { background-position: -1000px 0; } /* Matches SVG width */
                to { background-position: 0 0; }
            }
            @keyframes car-bounce {
                0%, 100% { transform: translate(-50%, 0); }
                50% { transform: translate(-50%, -5px); }
            }
        </style>
    </head>
    <body>
        <div class="welcome-container">
            <h1>Welcome to the Uber-Lite Backend API!</h1>
            <p>A backend service that matches riders with drivers in real-time.</p>
            <p>Click the link below to access the interactive API documentation.</p>
            <a href="/docs">Go to API Docs (/docs)</a>
        </div>

        <div class="scene">
            <div class="city"></div>
            <div class="car">
                <div class="car-body">🚕</div>
            </div>
            <div class="road"></div>
        </div>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content, status_code=200)


@app.get("/health")
def health_check():
    return {"status": "ok"}

