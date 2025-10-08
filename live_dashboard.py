import streamlit as st
import pandas as pd
from transformers import pipeline
import spacy
import time
import plotly.express as px

st.set_page_config(layout="wide", page_title="Live Analysis Dashboard")

@st.cache_resource
def load_models():
    print("Loading models...")
    sentiment_model = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
    ner_model = spacy.load("en_core_web_sm")
    print("Models loaded.")
    return sentiment_model, ner_model


sentiment_model, ner_model = load_models()
STREAM_FILE = "live_stream.csv"

st.title("📡 Live Sentiment Analysis Command Center")

if 'history' not in st.session_state:
    st.session_state.history = pd.DataFrame(columns=['Timestamp', 'Text', 'Sentiment', 'Positive', 'Negative'])

placeholder = st.empty()

while True:
    try:
        df = pd.read_csv(STREAM_FILE)
        review_text = df['Text'].iloc[0]

        if not st.session_state.history.empty and st.session_state.history['Text'].iloc[-1] == review_text:
            time.sleep(1)
            continue

        result = sentiment_model(review_text[:512])[0]
        sentiment = result['label']

        new_row = {
            'Timestamp': pd.to_datetime('now', utc=True),
            'Text': review_text, 'Sentiment': sentiment,
            'Positive': 1 if sentiment == 'POSITIVE' else 0,
            'Negative': 1 if sentiment == 'NEGATIVE' else 0
        }
        st.session_state.history = pd.concat([st.session_state.history, pd.DataFrame([new_row])], ignore_index=True)

    except (FileNotFoundError, pd.errors.EmptyDataError, IndexError):
        time.sleep(1)
        continue

    with placeholder.container():
        total_reviews = len(st.session_state.history)
        positive_count = st.session_state.history['Positive'].sum()
        negative_count = st.session_state.history['Negative'].sum()

        st.subheader("Live Metrics (Overall)")
        kpi1, kpi2, kpi3 = st.columns(3)
        kpi1.metric("Total Reviews", total_reviews)
        kpi2.metric("Positive", positive_count)
        kpi3.metric("Negative", negative_count)

        st.markdown("---")

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Sentiment Over Time")
            time_series_data = st.session_state.history.set_index('Timestamp')
            time_series_data = time_series_data[['Positive', 'Negative']].cumsum()
            st.line_chart(time_series_data)

        with col2:
            st.subheader("Overall Sentiment Distribution")
            if total_reviews > 0:
                fig = px.pie(values=[positive_count, negative_count], names=['Positive', 'Negative'],
                             color=['Positive', 'Negative'],
                             color_discrete_map={'Positive': 'green', 'Negative': 'red'})
                st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")

        st.subheader("Recent Reviews Log")
        for i, row in st.session_state.history.tail(5).sort_index(ascending=False).iterrows():
            st.markdown(f"**Review:** *{row['Text']}*")
            if row['Sentiment'] == 'POSITIVE':
                st.success(f"**Sentiment: {row['Sentiment']}**")
            else:
                st.error(f"**Sentiment: {row['Sentiment']}**")

                doc = ner_model(row['Text'])
                entities = [ent.text for ent in doc.ents if ent.label_ in ['PRODUCT', 'ORG', 'GPE', 'PERSON']]
                if entities:
                    st.warning(f"**Key Topics Mentioned:** {', '.join(entities)}")
            st.markdown("---")

    time.sleep(1)