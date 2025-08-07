# Voice Shopping Assistant - Frontend

This is the React frontend for the Voice-Enabled Virtual Shopping Assistant.

## Features

- 🎤 Voice command recognition using Web Speech API
- 🔍 Product search functionality
- 🛒 Shopping cart management
- 📱 Responsive design
- 🎨 Modern UI with glassmorphism effects

## Prerequisites

- Node.js (version 14 or higher)
- npm or yarn

## Installation

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

## Running the Application

1. Start the development server:
   ```bash
   npm start
   ```

2. Open [http://localhost:3000](http://localhost:3000) to view it in the browser.

3. Make sure the backend server is running on `http://localhost:5000` before testing voice commands.

## Available Scripts

- `npm start` - Runs the app in development mode
- `npm build` - Builds the app for production
- `npm test` - Launches the test runner
- `npm eject` - Ejects from Create React App (one-way operation)

## Voice Commands

Try these voice commands:

- "Search for iPhone"
- "Find MacBook"
- "Add Samsung Galaxy to cart"
- "Show cart"
- "Display my cart"

## Browser Compatibility

The voice recognition feature requires a modern browser that supports the Web Speech API:
- Chrome (recommended)
- Edge
- Safari (limited support)
- Firefox (limited support)

## Project Structure

```
frontend/
├── public/
│   └── index.html
├── src/
│   ├── App.js                 # Main application component
│   ├── api.js                 # API utility functions
│   ├── components/
│   │   ├── VoiceCommandButton.js  # Voice recognition component
│   │   ├── ProductList.js         # Product display component
│   │   └── Cart.js               # Shopping cart component
│   └── styles/
│       └── app.css              # Application styles
└── package.json
``` 