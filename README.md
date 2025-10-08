# 📡 Live Sentiment Analysis Command Center

This project is an end-to-end data pipeline that demonstrates the integration of Big Data Analysis (BDA), Natural Language Processing (NLP), and Deep Learning (DL) to perform real-time sentiment analysis on a stream of product reviews.

The system simulates a live feed of customer reviews, analyzes the sentiment of each review on the fly, and presents the findings in a dynamic "Command Center" dashboard that updates automatically.

*Note: You can replace the URL above with a link to a GIF or screenshot of your dashboard.*

## ✨ Features

* **Real-Time Stream Processing:** Simulates a live data feed and processes reviews as they arrive, showcasing BDA principles.

* **Live KPI Dashboard:** Tracks overall metrics (total, positive, negative reviews) and visualizes them with live-updating charts.

* **Deep Learning Sentiment Analysis:** Utilizes a pre-trained **DistilBERT** model to classify review sentiment with high accuracy.

* **Automated Topic Extraction:** For negative reviews, the system automatically performs **Named Entity Recognition (NER)** to identify and display key topics of complaint (e.g., product names, brands).

* **Time-Series Analysis:** A live line chart tracks the cumulative sentiment over time, revealing trends as they happen.

## 🛠️ Technology Stack

* **Language:** Python

* **Big Data Analysis:** **Pandas** for data handling and a custom script to simulate a high-velocity data stream.

* **Deep Learning:** **PyTorch** & **Hugging Face `transformers`** library.

* **Natural Language Processing:**

  * **`transformers` Pipeline** for Sentiment Analysis.

  * **`spaCy`** for Named Entity Recognition (NER).

* **Frontend & Visualization:** **Streamlit**, **Plotly Express**.

## 🏗️ System Architecture

The project uses a **Producer-Consumer** model to simulate a real-time streaming pipeline:

1. **Producer (`stream_producer.py`):** This script acts as the data source. It reads the large `Reviews.csv` dataset and "publishes" one review every 3 seconds to a temporary file (`live_stream.csv`). This simulates a live data feed.

2. **Consumer (`live_dashboard.py`):** This is the Streamlit web application. It continuously watches the stream file, ingests new reviews, performs the DL/NLP analysis, and updates the dashboard visualizations in real-time.

This decoupled architecture is a common pattern in big data systems and demonstrates a scalable approach to data processing.

## 🚀 How to Run

### Prerequisites
- Python 3.8+
- **The "Amazon Fine Food Reviews" dataset from Kaggle.** You must download this yourself and place the `Reviews.csv` file in the project's root folder. You can find it here: [https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews](https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews)

### 1. Clone the Repository


git clone https://github.com/Gaurang2737/sentiment-analysis-dashboard.git
cd your-repo-name


### 2. Set Up a Virtual Environment & Install Dependencies


Create and activate a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows use venv\Scripts\activate

Install required packages
pip install -r requirements.txt

Download the spaCy NLP model
python -m spacy download en_core_web_sm


### 3. Run the System

You will need to open **two separate terminals**.

**In Terminal 1, start the data producer:**


python stream_producer.py


**In Terminal 2, start the live dashboard:**


streamlit run live_dashboard.py


Your web browser will open with the "Live Sentiment Analysis Command Center", which will start updating as the producer sends data.
