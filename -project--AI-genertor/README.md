# AI Project Idea Generator 🚀

An intelligent engineering project recommendation engine built with Flask and OpenAI. Tailored for engineering students to create portfolio-ready projects with sensor integration, cost breakdowns, and full source code.

## ✨ Features
- **Smart Generator**: Input Domain, Budget, Skill Level, and College to get 5 customized project ideas.
- **100+ Sensor Database**: Pre-populated catalog with prices (₹), datasheets, and voltages.
- **Premium UI**: Modern dark-mode glassmorphism interface with smooth animations.
- **Interactive Charts**: Visual cost breakdown for every project using Chart.js.
- **On-Demand Code**: Generate full Flask and Hardware code logic with one click.
- **Export Ready**: Download projects as source-controlled ZIP files.

## 🛠️ Tech Stack
- **Backend**: Python Flask, SQLAlchemy, OpenAI API
- **Frontend**: HTML5, Vanilla CSS (Glassmorphism), JavaScript (AJAX, Chart.js)
- **Database**: SQLite (Projects, Sensors)

## 🚀 Setup Instructions
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set up environment variables:
   - Create a `.env` file and add `OPENAI_API_KEY=your_key_here`.
3. Seed the database:
   ```bash
   python seeds.py
   ```
4. Run the application:
   ```bash
   python run.py
   ```
   Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## 📁 Project Structure
- `app.py`: Main routes and application logic.
- `models.py`: Database schema for Projects and Sensors.
- `seeds.py`: Initial data for sensors and templates.
- `utils/ai_generator.py`: Prompt engineering and OpenAI integration.
- `static/css/style.css`: Premium design system.
- `templates/`: Glassmorphism HTML layouts.
- `utils/zip_exporter.py`: ZIP export functionality.
