import sys
from src.vector_store import VectorStoreBuilder
from src.recommender import AnimeRecommender
from src.data_loader import DataLoader
from config.config import GROQ_API_KEY, MODEL_NAME
from utils.custom_exceptions import CustomException
from utils.logger import get_logger


logger = get_logger(__name__)


class AnimeRecommendationPipeline:
    def __init__(self, persist_directory="chroma_db"):
        try:
            logger.info("Starting the Anime Recommendation Pipeline")
            vector_build  = VectorStoreBuilder(csv_path="",persist_directory=persist_directory)
            retriever = vector_build.load_vector_store().as_retriever()

            self.recommender = AnimeRecommender(retriever, GROQ_API_KEY, MODEL_NAME)
            logger.info("Anime Recommendation Pipeline initialized successfully")
        except Exception as e:
            raise CustomException(e, sys) from e

    def recommend_anime(self, query:str) -> str:
        try:
            logger.info(f"Recommending anime for query: {query}")

            result = self.recommender.get_recommendation(query)
            logger.info(f"Anime recommendation: {result}")
            return result
        except Exception as e:
            raise CustomException(e, sys) from e
