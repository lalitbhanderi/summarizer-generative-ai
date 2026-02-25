# Summarizer Generative AI

A Python application that generates concise summaries for long texts using the Groq AI API with the LLaMA 3.3 70B model.

## 📋 Overview

This project demonstrates how to use the Groq API to generate AI-powered text summarizations. The application sends a long text prompt to the LLaMA 3.3 70B Versatile model and receives a concise summary in response.

## ✨ Features

- **AI-Powered Text Summarization**: Leverages the powerful LLaMA 3.3 70B model via Groq API
- **Environment Variable Management**: Secure API key handling using `.env` file
- **Simple and Clean Code**: Easy to understand and modify for your own use cases

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- A Groq API key (get one from [Groq Console](https://console.groq.com))

### Installation Steps

Follow these steps to set up and run the project:

#### 1. Clone the Repository

```bash
git clone <repository-url>
cd summarizer-generative-ai
```

#### 2. Create a Virtual Environment

Creating a virtual environment helps isolate project dependencies.

```bash
python -m venv venv
```

#### 3. Activate the Virtual Environment

**On Windows:**
```bash
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

#### 4. Install Dependencies

Install all required packages from `requirements.txt`:

```bash
pip install -r requirements.txt
```

#### 5. Set Up Environment Variables

Create a `.env` file in the project root directory:

```bash
# Create .env file
echo GROQ_API_KEY=your_api_key_here > .env
```

Replace `your_api_key_here` with your actual Groq API key.

**Example `.env` file:**
```
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

#### 6. Run the Application

```bash
python summarize_text.py
```

## 📦 Dependencies

The project uses the following Python packages:

- **groq**: Official Groq API client for Python
- **python-dotenv**: Loads environment variables from `.env` file
- **annotated-types**: Type annotation utilities

All dependencies are listed in `requirements.txt`.

## 🔧 How It Works

1. **Environment Setup**: The application loads the Groq API key from the `.env` file using `python-dotenv`
2. **Client Initialization**: Creates a Groq client instance with the API key
3. **Prompt Submission**: Sends a user message requesting a summary of a long text
4. **Response Generation**: The LLaMA 3.3 70B model processes the request and generates a concise summary
5. **Output Display**: The generated summary is printed to the console

## 📝 Code Structure

```
summarizer-generative-ai/
│
├── summarize_text.py     # Main application file
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (API key)
├── venv/                 # Virtual environment (created after setup)
└── README.md            # Project documentation
```

## 🎨 Customization

You can easily modify the summarization prompt by changing the `content` field in `summarize_text.py`:

```python
chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": f"Please summarize the following text:\n\n{text}",
        }
    ],
    model="llama-3.3-70b-versatile",
)
```

## 🔐 Security Notes

- **Never commit your `.env` file** to version control
- Add `.env` to your `.gitignore` file
- Keep your API key confidential

## 🛠️ Troubleshooting

### Common Issues

**Issue**: `ModuleNotFoundError: No module named 'groq'`
- **Solution**: Make sure you've activated the virtual environment and installed dependencies

**Issue**: `AuthenticationError` or API key errors
- **Solution**: Verify your `.env` file contains the correct `GROQ_API_KEY`

**Issue**: Virtual environment activation not working
- **Solution**: On Windows, you may need to run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` in PowerShell

## 📚 Resources

- [Groq API Documentation](https://console.groq.com/docs)
- [LLaMA Model Information](https://www.llama.com/)
- [Python Virtual Environments Guide](https://docs.python.org/3/tutorial/venv.html)

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork this project and submit pull requests with improvements or new features!

---

**Happy Summarizing! 📝✨**
