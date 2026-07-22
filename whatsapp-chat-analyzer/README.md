# 📱 WhatsApp Chat Analyzer

A powerful, interactive web application to analyze your WhatsApp chat exports with beautiful visualizations and deep insights.

Built as a learning project to master Python, Pandas, Streamlit, and Data Analysis.

---

## ✨ Features

### Core Analysis
- **Robust Chat Parsing** (supports Android & basic iOS formats)
- **Sentiment Analysis** using VADER (Positive, Neutral, Negative)
- **Emoji Analysis** with frequency
- **Response Time Analysis** (how fast people reply)
- **Word Frequency & Word Cloud**

### Visualizations
- Interactive Plotly charts
- Messages by sender, day of week, and month
- Top participants bar charts

### User Experience
- Clean multi-tab Streamlit interface
- File upload with live preview
- Advanced filters (by sender and date range)
- One-click CSV export
- Real-time status messages

---

## 🚀 How to Run

### 1. Clone / Download the project
```bash
git clone <your-repo-url>
cd whatsapp-chat-analyzer



python -m venv .whatsapp
.whatsapp\Scripts\Activate
pip install -r requirements.txt


streamlit run app/main.py


whatsapp-chat-analyzer/
├── app/                 # Streamlit UI
├── src/                 # Core logic (Parser, Analyzer)
├── data/sample/         # Sample chat for testing
├── notebooks/           # Exploration notebooks
├── exports/             # Generated reports
├── requirements.txt
└── README.md



Technologies Used

Python 3.10+
Streamlit – Web interface
Pandas & NumPy – Data manipulation
Plotly – Interactive visualizations
VADER – Sentiment analysis
WordCloud – Word visualization
emoji – Emoji processing


📋 How to Use

Export your WhatsApp chat (Without Media)
Upload the .txt file
Explore insights across different tabs
Apply filters and download report


🎯 Learning Outcomes
Through this project, you will learn:
Text parsing and regex
Professional project structure
Building interactive data dashboards
Sentiment analysis on real-world text
Clean code practices and modular design