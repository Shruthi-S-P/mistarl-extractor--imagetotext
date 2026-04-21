# Mistral AI Diagram Extractor

A modern web application that uses Mistral AI's OCR capabilities to extract handwritten text, LaTeX equations, and diagrams from images with intelligent Q&A detection and beautiful rendering.

## ✨ Features

- **📝 Text Extraction** - Advanced OCR for handwritten and printed text
- **📐 LaTeX Support** - Preserves and beautifully renders mathematical equations with MathJax
- **🖼️ Diagram Detection** - Automatically extracts all embedded diagrams and figures
- **❓ Smart Q&A Detection** - Automatically detects questions and answers, displays in dedicated panels
- **🎨 Two-Mode Display** - Adapts layout based on content type
- **📤 Drag & Drop** - Intuitive image upload interface
- **💾 Download Diagrams** - Save all extracted figures with one click

## 🚀 Quick Start

### 1. Install Dependencies

```bash
venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure API Key

Edit `.env` with your Mistral AI API key:
```
MISTRAL_API_KEY=your_api_key_here
```

### 3. Run the Application

```bash
python app.py
```

Open browser to: **http://localhost:5000**

## 📊 View Results Flow

The application intelligently displays results in two modes:

### **Q&A Mode** (when questions detected)
- **Panel 1**: Original Image
- **Panel 2**: Question
- **Panel 3**: Answers & Solutions
- **Panel 4**: Detected Figures

### **Content Mode** (regular documents)
- **Panel 1**: Original Image
- **Panel 2**: Extracted Content (LaTeX rendered beautifully)
- **Panel 3**: Detected Figures

## 📁 Project Structure

```
mistral-diagram-extractor/
├── .env                    # API key configuration
├── app.py                  # Main Flask application (clean architecture)
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── modules/                # Core modules (fully modularized)
│   ├── __init__.py         # Module exports
│   ├── ocr_processor.py    # Mistral OCR integration with retry logic
│   ├── qa_parser.py        # Q&A detection and separation
│   ├── html_builder.py     # HTML conversion with LaTeX support
│   ├── routes.py           # Flask routes with error handling
│   ├── template.py         # Template builder (orchestrates components)
│   ├── template_styles.py  # CSS styles (organized by component)
│   ├── template_html.py    # HTML structure (separated sections)
│   ├── template_scripts.py # JavaScript logic (modular functions)
│   └── utils.py            # Helper functions
├── uploads/                # Temporary upload storage
└── detected_diagrams/      # Extracted diagrams storage
```

## 🏗️ Architecture

### Backend Modules

| Module | Responsibility |
|--------|---------------|
| `ocr_processor.py` | Mistral AI OCR API calls, strikethrough detection, diagram extraction |
| `qa_parser.py` | Intelligent Q&A pair detection from OCR output |
| `html_builder.py` | Markdown-to-HTML conversion, LaTeX preservation, diagram embedding |
| `routes.py` | HTTP endpoints, file validation, error handling |
| `utils.py` | Common utilities (file validation, text processing) |
| `template.py` | Template builder that orchestrates CSS, HTML, and JS modules |
| `template_styles.py` | CSS styles organized by component (header, panels, upload, etc.) |
| `template_html.py` | HTML structure separated into logical sections |
| `template_scripts.py` | JavaScript functions for file handling, rendering, and utilities |

### Frontend Features

- **Responsive Design** - Adapts to different screen sizes
- **MathJax Integration** - Beautiful LaTeX rendering
- **Two-Mode Layout** - Automatic switching between Q&A and Content modes
- **Interactive UI** - Drag & drop, hover effects, smooth animations

## 🔧 API Models Used

- **`mistral-ocr-latest`** - Primary OCR processing
- **`pixtral-12b-2409`** - Vision analysis for strikethrough detection

## 📝 Usage Guide

1. **Upload** an image (PNG, JPG, JPEG, max 16MB)
   - Drag & drop or click to browse
   
2. **Extract** content
   - Click "Extract Content" button
   - Wait for Mistral AI processing
   
3. **View** results
   - Results automatically display in appropriate mode
   - Q&A Mode for worksheets/exams
   - Content Mode for documents/notes
   
4. **Save** diagrams
   - Click "💾 Save" to download all figures

## 🎨 UI/UX Highlights

- Modern gradient design with smooth animations
- Color-coded panels for easy identification
- Hover effects and transitions for interactivity
- Scrollable panels with custom scrollbars
- Responsive grid layout (4-column → 2-column → 1-column)

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| "Invalid API key" | Check your `.env` file and verify API key |
| "502 Bad Gateway" | Mistral API temporarily unavailable, try again |
| "Rate limit exceeded" | Wait a moment before retrying |
| No diagrams detected | Ensure diagrams are clearly visible in the image |
| Q&A not detected | Format questions as "Q1:" and answers as "A1:" or "Ans:" |

## 📄 License

This project is provided as-is for educational and personal use.

## 🙏 Acknowledgments

- Powered by [Mistral AI](https://mistral.ai) OCR
- LaTeX rendered with [MathJax](https://www.mathjax.org)
- Built with Flask and modern web technologies
