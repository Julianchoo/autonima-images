# Autonima Images

A professional AI-powered image generation and analysis platform built with Flask and Google's Gemini AI.

![Autonima Images](https://img.shields.io/badge/AI-Image%20Generation-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.8+-green?style=for-the-badge)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-red?style=for-the-badge)

## Features

🎨 **Image Generation** - Create stunning images from text descriptions using Google's Gemini AI  
📷 **Image Analysis** - Upload and analyze images with AI-powered insights  
💬 **Interactive Chat** - Clean, professional interface for seamless AI interaction  
⬇️ **Download Support** - Save generated images directly to your device  
🎭 **Professional UI** - Modern dark theme designed for creative professionals  

## Screenshots

### Main Interface
The application features a professional dark theme optimized for creative work:
- Clean chat interface with AI assistant
- Image upload and preview functionality  
- Real-time generation status updates
- Download buttons for generated content

## Installation

### Prerequisites
- Python 3.8 or higher
- Google Gemini API key

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/juliankorn/autonima-images.git
   cd autonima-images
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API Key**
   Create a `.env` file in the root directory:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   Open your browser and navigate to `http://localhost:5000`

## Usage

### Image Generation
1. Type a description of the image you want to generate
2. Click "Send" to submit your request
3. Wait for the AI to process and generate your image
4. Download the generated image using the download button

### Image Analysis
1. Click "📷 Upload Image" to select an image file
2. Optionally add a text prompt for specific analysis
3. Click "Send" to analyze the image
4. View the AI's detailed analysis and insights

### Supported Features
- **Text-to-Image**: Generate images from detailed text descriptions
- **Image Analysis**: Get insights, descriptions, and analysis of uploaded images  
- **Multi-modal Chat**: Combine text and images in conversations
- **High-Quality Output**: Professional-grade image generation
- **Real-time Processing**: Live status updates during generation

## Technical Stack

- **Backend**: Flask (Python web framework)
- **AI Engine**: Google Gemini 2.5 Flash Image Preview
- **Frontend**: HTML5, CSS3, JavaScript
- **Image Processing**: Pillow (PIL)
- **Environment Management**: python-dotenv

## API Configuration

The application uses Google's Gemini AI API. To get your API key:

1. Visit [Google AI Studio](https://aistudio.google.com/)
2. Sign in with your Google account
3. Generate an API key
4. Add it to your `.env` file

## Project Structure

```
autonima-images/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main web interface
├── test_generation.py    # API testing script
├── playground.ipynb      # Development notebook
└── README.md            # This file
```

## Development

### Testing Image Generation
Use the included test script to verify your API configuration:
```bash
python test_generation.py
```

### Development Mode
Run the application in debug mode for development:
```bash
python app.py
```
The application will automatically reload when you make changes to the code.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Author

**Julian Korn**
- GitHub: [@juliankorn](https://github.com/juliankorn)

## Acknowledgments

- Google Gemini AI for powerful image generation capabilities
- Flask community for the excellent web framework
- Contributors and users who help improve this project

---

*Autonima Images - Professional AI Image Generation Platform*