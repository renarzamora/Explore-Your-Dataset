# 🧑‍💻 Explore Your Dataset — Streamlit AI Chat App

Unlock the secrets hidden in your data simply by asking questions! This app provides a friendly chat interface to explore your spreadsheets, uncover insights, and even create images on the fly, all in plain English.

## Features

- **CSV Upload**: Securely upload and preview dataset files.
- **Conversational Querying**: Ask questions about your data using natural language.
- **Rich Responses**: AI answers delivered via chat UI, including images and charts.
- **Session Memory**: Conversation and state persist through your session.
- **Custom Teams**: Plug-and-play AI agent teams via Docker backend.
- **Professional UI**: Modern layout with avatars and design assets for clarity.

## Project Structure
```
├── app_mem.py # Main Streamlit entry
├── data_mem.py # Team orchestration logic
├── helpers.py # Shared UI and utility functions
├── assets/ # Avatars and icon images
├── temp/ # Temporary files, Docker artifacts, outputs
├── requirements.txt # Python dependencies
├── README.md
```

## 📊 Dataset
use: https://www.kaggle.com/datasets/shivamb/netflix-shows

## Getting Started

1. **Clone the repo**
git clone https://github.com/renarzamora/Explore-Your-Dataset.git
cd your-repo

2. **Set up Python environment (always, always recommended!)**
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

3. **🌐 Run the app**
streamlit run app_mem.py


4. **Navigate to** [http://localhost:8501](http://localhost:8501) in your browser.

5. **Usage**
- Upload a CSV from the sidebar.
- Ask questions in the chat input.
- View responses, images, and generated charts inline.

## Customization

- **Avatars**: Replace images in `/assets/` with your own branding.
- **Agent Team**: Modify `team_config` and `orchestrate` in `data_mem.py` for custom agent behavior.
- **File Handling**: All data stored in `/temp/`. For security, periodic cleanup or persistent storage is recommended.

## Tips

- For large or sensitive datasets, adjust file upload and caching configs in Streamlit as needed.
- Extend the app with new widgets or charting libraries for richer analytics.

## 🛠️ Technology Used
Python 3.11+ 
Streamlit
asyncio
Pandas
Docker


## ## 🚀 Demo
watch it here: https://www.youtube.com/watch?v=Wqso6XdeLzc

## License

MIT License. See [LICENSE](LICENSE).

by Renar zamora Data Scientist / AI engineer
[Profile: ](https://www.linkedin.com/in/renar-arnoldo-zamora-54bb9024/)