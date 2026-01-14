"""
Static File Serving and React SPA Support
"""
import os
from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, HTMLResponse
import logging

from app.core.config import settings


logger = logging.getLogger(__name__)


def setup_static_files(app: FastAPI):
    """
    Configure static file serving for React app
    This must be called LAST after all API routes are registered
    """
    static_dir = Path(settings.STATIC_DIR)
    
    if not static_dir.exists():
        logger.warning(
            f"Static directory '{static_dir}' not found. "
            "React app will not be served. "
            "Build your React app first."
        )
        
        # Add a placeholder route
        @app.get("/")
        async def root():
            return HTMLResponse(
                content="""
                <html>
                    <body>
                        <h1>Welcome to Predomics API</h1>
                        <p>API is running. Visit <a href="/api/docs">/api/docs</a> for API documentation.</p>
                        <p><strong>Note:</strong> React frontend not found. Build your React app to the 'dist' directory.</p>
                    </body>
                </html>
                """,
                status_code=200
            )
        return
    
    # Check for index.html
    index_path = static_dir / "index.html"
    if not index_path.exists():
        logger.warning(f"index.html not found in {static_dir}")
        return
    
    # Mount static files (CSS, JS, images, etc.)
    app.mount(
        "/assets",
        StaticFiles(directory=str(static_dir / "assets")),
        name="assets"
    )
    
    # Serve other static files if they exist
    for static_folder in ["static", "images", "fonts"]:
        folder_path = static_dir / static_folder
        if folder_path.exists():
            app.mount(
                f"/{static_folder}",
                StaticFiles(directory=str(folder_path)),
                name=static_folder
            )
    
    # Catch-all route for React Router (SPA)
    # This MUST be last to avoid catching API routes
    @app.get("/{full_path:path}")
    async def serve_react_app(request: Request, full_path: str):
        """
        Serve React app for all non-API routes
        Supports React Router by always serving index.html
        """
        # Don't intercept API routes
        if full_path.startswith("api/"):
            return HTMLResponse(content="Not Found", status_code=404)
        
        # Try to serve the specific file if it exists
        file_path = static_dir / full_path
        
        # Serve actual files (like favicon.ico, manifest.json, etc.)
        if file_path.is_file():
            return FileResponse(file_path)
        
        # For everything else, serve index.html (React Router will handle routing)
        return FileResponse(index_path)
    
    logger.info(f"Static files configured. Serving React app from {static_dir}")
