import streamlit as st
from pipeline.pipeline import AnimeRecommendationPipeline
from dotenv import load_dotenv

load_dotenv()

@st.cache_resource
def load_pipeline():
    return AnimeRecommendationPipeline()

pipeline = load_pipeline()

st.title("Anime Recommender")

query = st.text_input("Enter your query")

if st.button("Recommend"):  
    with st.spinner("Recommending anime..."):
        result = pipeline.recommend_anime(query)
        st.write(result)