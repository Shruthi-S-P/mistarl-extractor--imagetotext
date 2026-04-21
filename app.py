"""
Mistral AI Diagram Extractor - Web UI
Extracts text and diagrams from images using Mistral AI OCR.

Features:
- Text extraction as plain text
- All diagrams extracted inline
- Q&A mode for question/answer documents
- Content mode for regular documents
- LaTeX rendering with MathJax
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from flask import Flask

from modules.routes import register_routes
from modules.template import HTML_TEMPLATE


class DiagramExtractorApp:
    """Flask application factory for the Diagram Extractor."""
    
    def __init__(self):
        """Initialize the application."""
        self.app = Flask(__name__)
        self.app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload
        
        # Load environment variables
        load_dotenv()
        
        # Setup directories
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.upload_folder = os.path.join(self.base_dir, "uploads")
        self.detected_diagrams_folder = os.path.join(self.base_dir, "detected_diagrams")
        
        # Create folders if they don't exist
        self._create_directories()
        
        # Get API key
        self.api_key = os.getenv("MISTRAL_API_KEY")
        if not self.api_key:
            raise ValueError("MISTRAL_API_KEY not found in .env file")
        
        # Register routes
        self._register_routes()
    
    def _create_directories(self):
        """Create necessary directories for uploads and diagrams."""
        for folder in [self.upload_folder, self.detected_diagrams_folder]:
            Path(folder).mkdir(parents=True, exist_ok=True)
    
    def _register_routes(self):
        """Register all routes with the Flask app."""
        register_routes(
            self.app,
            self.upload_folder,
            self.detected_diagrams_folder,
            self.api_key,
            HTML_TEMPLATE
        )
    
    def run(self, debug=True, host="0.0.0.0", port=5000):
        """
        Run the Flask application.
        
        Args:
            debug: Enable debug mode
            host: Host to bind to
            port: Port to listen on
        """
        print("=" * 60)
        print("  MISTRAL DIAGRAM EXTRACTOR")
        print("=" * 60)
        print("\nStarting server...")
        print(f"🌐 Open: http://{host}:{port}")
        print("\nPress Ctrl+C to stop\n")
        self.app.run(debug=debug, host=host, port=port)


def create_app():
    """
    Application factory function.
    
    Returns:
        Flask application instance
    """
    extractor_app = DiagramExtractorApp()
    return extractor_app.app


if __name__ == "__main__":
    app = create_app()
    app.run()
