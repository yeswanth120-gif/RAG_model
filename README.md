# 🤖 RAG Intelligence - Document Query System

A professional Retrieval-Augmented Generation (RAG) system built with Flask, Pinecone, and OpenRouter for intelligent document querying.

## ✨ Features

- **Modern Web Interface**: Clean, responsive UI with real-time chat
- **PDF Document Processing**: Upload and query multiple PDF documents
- **Intelligent Retrieval**: Vector-based document search using Pinecone
- **AI-Powered Responses**: Powered by OpenRouter's language models
- **Professional Design**: Modern glassmorphism UI with smooth animations
- **Real-time Chat**: Interactive conversation with your documents

## 🏗️ Architecture

```
├── Frontend (HTML/CSS/JS) → Flask Backend → RAG Pipeline
├── User Interface          ├── API Routes   ├── Document Loader
├── Chat Interface          ├── Error Handle ├── Text Splitter
└── Responsive Design       └── JSON API     ├── Vector Store (Pinecone)
                                            ├── LLM (OpenRouter)
                                            └── Response Generation
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Pinecone account and API key
- OpenRouter account and API key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/rag-intelligence.git
   cd rag-intelligence
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup environment variables**
   Create a `.env` file:
   ```bash
   PINECONE_API_KEY=your_pinecone_api_key_here
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   PINECONE_ENV=your_pinecone_environment
   ```

5. **Prepare your documents**
   - Place PDF files in the `data/` directory
   - Run the setup script to create embeddings:
   ```bash
   python rag_setup.py
   ```

6. **Start the application**
   ```bash
   python app.py
   ```

7. **Open in browser**
   ```
   http://localhost:5000
   ```

## 📁 Project Structure

```
RAG_model/
├── static/
│   ├── style.css          # Modern UI styling
│   └── script.js          # Interactive frontend
├── templates/
│   └── index.html         # Main web interface
├── data/                  # PDF documents (gitignored)
├── rag_setup.py          # Document processing & embedding
├── rag_query.py          # Command-line interface
├── app.py               # Flask web application
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🔧 Configuration

### API Keys Setup

1. **Pinecone**: Get your API key from [Pinecone Console](https://app.pinecone.io/)
2. **OpenRouter**: Get your API key from [OpenRouter](https://openrouter.ai/keys)

### Customization

- **Model Selection**: Change the embedding model in `rag_setup.py`
- **LLM Model**: Modify the model in `app.py` (gpt-4o-mini, claude, etc.)
- **Chunk Size**: Adjust text splitting parameters in `rag_setup.py`
- **UI Theme**: Customize colors and styling in `static/style.css`

## 🛠️ Usage

### Web Interface

1. Start the Flask application
2. Open http://localhost:5000 in your browser
3. Type questions about your documents
4. Get instant, contextual answers

### Command Line

```bash
python rag_query.py
```

### API Endpoint

```bash
curl -X POST http://localhost:5000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the grace period for premium payment?"}'
```

## 📊 Supported Features

- ✅ PDF document processing
- ✅ Multiple document support
- ✅ Vector similarity search
- ✅ Real-time chat interface
- ✅ Error handling & validation
- ✅ Responsive design
- ✅ API endpoint for integration
- ✅ Health check endpoint

## 🔒 Security

- API keys are stored in environment variables
- Sensitive files are gitignored
- Input validation and sanitization
- Error handling without exposing internals

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Troubleshooting

### Common Issues

1. **"No documents found"**: Make sure PDF files are in the `data/` directory
2. **API errors**: Verify your API keys in the `.env` file
3. **Import errors**: Ensure all dependencies are installed
4. **Port conflicts**: Change the port in `app.py` if 5000 is busy

### Getting Help

- Check the [Issues](https://github.com/yourusername/rag-intelligence/issues) page
- Create a new issue with detailed error information
- Include your Python version and OS details

## 🙏 Acknowledgments

- [LangChain](https://langchain.com/) for the RAG framework
- [Pinecone](https://pinecone.io/) for vector database
- [OpenRouter](https://openrouter.ai/) for LLM access
- [Flask](https://flask.palletsprojects.com/) for the web framework
