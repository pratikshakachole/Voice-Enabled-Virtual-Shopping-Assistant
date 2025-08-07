# 🎤 Voice-Enabled Virtual Shopping Assistant

A modern web application that allows users to search for products and manage their shopping cart using voice commands. Built with React frontend and Flask backend.

## 🌟 Features

- **Voice Command Recognition**: Use natural language to interact with the shopping assistant
- **Product Search**: Search for products by name or category
- **Shopping Cart Management**: Add items to cart and view cart contents
- **Modern UI**: Beautiful, responsive design with glassmorphism effects
- **Real-time Updates**: Instant feedback for voice commands
- **Cross-platform**: Works on desktop and mobile devices

## 🏗️ Tech Stack

### Backend
- **Python 3.8+**
- **Flask** - Web framework
- **Flask-CORS** - Cross-origin resource sharing
- **Regex** - Command parsing

### Frontend
- **React 18** - UI framework
- **Web Speech API** - Voice recognition
- **CSS3** - Modern styling with animations
- **Fetch API** - HTTP requests

## 📁 Project Structure

```
voice-shopping-assistant/
├── backend/
│   ├── app.py                 # Flask application
│   ├── command_parser.py      # Voice command parsing logic
│   ├── products_data.py       # Product data and cart management
│   └── requirements.txt       # Python dependencies
│
├── frontend/
│   ├── public/
│   │   └── index.html         # Main HTML file
│   ├── src/
│   │   ├── App.js             # Main React component
│   │   ├── api.js             # API utility functions
│   │   ├── components/
│   │   │   ├── VoiceCommandButton.js  # Voice recognition component
│   │   │   ├── ProductList.js         # Product display component
│   │   │   └── Cart.js               # Shopping cart component
│   │   └── styles/
│   │       └── app.css        # Application styles
│   ├── package.json           # Node.js dependencies
│   └── README.md              # Frontend documentation
│
└── README.md                  # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Node.js 14 or higher
- Modern web browser (Chrome recommended for voice features)

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Start the Flask server:
   ```bash
   python app.py
   ```

The backend will be running on `http://localhost:5000`

### Frontend Setup

1. Open a new terminal and navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the React development server:
   ```bash
   npm start
   ```

The frontend will be running on `http://localhost:3000`

## 🎯 Voice Commands

The application supports the following voice commands:

### Search Commands
- "Search for iPhone"
- "Find MacBook"
- "Look for electronics"
- "Show me shoes"

### Cart Commands
- "Add iPhone to cart"
- "Put MacBook in cart"
- "Buy Samsung Galaxy"
- "Purchase Nike shoes"

### Cart Management
- "Show cart"
- "Display my cart"
- "What's in my cart"
- "View cart"

## 🎨 UI Features

- **Glassmorphism Design**: Modern glass-like UI elements
- **Responsive Layout**: Works on desktop, tablet, and mobile
- **Smooth Animations**: Hover effects and transitions
- **Voice Feedback**: Visual indicators during voice recognition
- **Error Handling**: User-friendly error messages

## 🔧 API Endpoints

### POST /process-command
Process voice commands and return appropriate responses.

**Request Body:**
```json
{
  "command": "search for iPhone"
}
```

**Response:**
```json
{
  "action": "search",
  "products": [...],
  "message": "Found 1 products matching 'iPhone'"
}
```

### GET /health
Health check endpoint.

## 🐛 Troubleshooting

### Voice Recognition Issues
- Ensure you're using a modern browser (Chrome recommended)
- Check that your microphone is enabled and working
- Make sure you're speaking clearly and in English
- Try refreshing the page if voice recognition stops working

### Backend Connection Issues
- Verify the Flask server is running on port 5000
- Check that CORS is properly configured
- Ensure no firewall is blocking the connection

### Frontend Issues
- Clear browser cache and cookies
- Check browser console for JavaScript errors
- Ensure all dependencies are installed correctly

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Web Speech API for voice recognition capabilities
- React team for the amazing framework
- Flask team for the lightweight web framework
- All contributors and testers

## 📞 Support

If you encounter any issues or have questions, please:
1. Check the troubleshooting section above
2. Search existing issues
3. Create a new issue with detailed information

---

**Happy Voice Shopping! 🛒🎤** 