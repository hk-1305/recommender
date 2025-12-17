from src.data_loader import DataLoader
from src.vector_store import VectorStoreBuilder
from dotenv import load_dotenv
from utils.logger import get_logger
from utils.custom_exceptions import CustomException
import sys
load_dotenv()

logger = get_logger(__name__)

def main():
    try:
        logger.info("Starting to build pipeline...")

        loader = DataLoader(r"C:\Users\U6077350\Documents\LLMops projects\Anime recommender\data\anime_with_synopsis.csv" , r"C:\Users\U6077350\Documents\LLMops projects\Anime recommender\data\anime_updated.csv")
        processed_csv = loader.load_and_process()

        logger.info("Data  loaded and processed...")

        vector_builder = VectorStoreBuilder(processed_csv)
        vector_builder.build_and_save_vector_store()

        logger.info("Vector store Built sucesfully....")

        logger.info("Pipeline built successfully....")
    except Exception as e:
            logger.error(f"Failed to execute pipeline {str(e)}")
            raise CustomException(e, sys) from e
    
if __name__=="__main__":
     main()
