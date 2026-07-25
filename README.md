# 🍽️ Restaurant Name and Menu Generator

An AI-powered web application that generates unique restaurant names and signature menu items based on selected cuisine types using Google's Gemini AI and LangChain.

## 🌟 Features

- **AI-Powered Generation**: Uses Google Gemini 2.5 Flash model for creative restaurant naming and menu creation
- **Multiple Cuisine Support**: Choose from 10 different cuisine types (Italian, Chinese, Mexican, Indian, French, Japanese, Mediterranean, Thai, American, Spanish)
- **Interactive Web Interface**: Clean and intuitive Streamlit-based UI
- **Real-time Generation**: Instant restaurant name and menu suggestions with loading indicators
- **Error Handling**: Robust error handling with user-friendly error messages

## 🏗️ Project Structure

```
LangChain_P1/
├── app.py                 # Main Streamlit application
├── langchain_helper.py    # LangChain logic and AI integration
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (API keys)
├── .gitignore            # Git ignore rules
└── README.md             # Project documentation
```

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **AI Framework**: LangChain
- **LLM**: Google Gemini 2.5 Flash
- **Language**: Python 3.10+
- **Environment Management**: python-dotenv

## 📋 Prerequisites

- Python 3.10 or higher
- Google AI API key (for Gemini access)
- Git (for cloning the repository)

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd LangChain_P1
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment Configuration
Create a `.env` file in the project root and add your Google AI API key:
```env
GOOGLE_API_KEY=your_google_ai_api_key_here
```

### 5. Verify Installation
Test the LangChain helper module:
```bash
python langchain_helper.py
```

## 🎯 Usage

### Running the Application
```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

### Using the Interface
1. Select a cuisine type from the sidebar dropdown
2. Wait for the AI to generate suggestions
3. View the recommended restaurant name and menu items
4. Try different cuisines for varied results

## 🔧 Core Components

### `app.py`
- Main Streamlit application interface
- Handles user interactions and UI rendering
- Integrates with the LangChain helper for AI functionality

### `langchain_helper.py`
- Contains the AI logic using LangChain and Google Gemini
- Implements prompt templates for restaurant naming and menu generation
- Provides the main generation function with error handling

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| streamlit | >=1.40.0 | Web application framework |
| langchain | >=1.2.0 | AI application framework |
| langchain-core | >=1.2.0 | Core LangChain components |
| langchain-google-genai | >=4.2.0 | Google AI integration |
| python-dotenv | >=1.0.1 | Environment variable management |
| google-genai | >=1.59.0 | Google AI SDK |

## 🔐 Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GOOGLE_API_KEY` | Google AI API key for Gemini access | Yes |

## 🎨 Features in Detail

### Restaurant Name Generation
- Uses creative prompting to generate fancy restaurant names
- Tailored to specific cuisine types
- Single, focused name suggestions

### Menu Item Generation
- Creates 5 signature menu items per restaurant
- Items are contextually relevant to the cuisine and restaurant name
- Returned as a comma-separated list for easy parsing

### User Experience
- Loading spinners during AI processing
- Success indicators for generated content
- Error handling with detailed exception information
- Responsive sidebar configuration

## 🚨 Error Handling

The application includes comprehensive error handling:
- API connection issues
- Invalid responses from the AI model
- Environment configuration problems
- User-friendly error messages with technical details

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🔗 Links

- [Streamlit Documentation](https://docs.streamlit.io/)
- [LangChain Documentation](https://python.langchain.com/)
- [Google AI Documentation](https://ai.google.dev/)

## 📞 Support

For issues and questions:
1. Check the error messages in the application
2. Verify your API key configuration
3. Ensure all dependencies are properly installed
4. Create an issue in the repository for bugs or feature requests
