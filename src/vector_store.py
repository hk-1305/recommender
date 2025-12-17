from turtle import setworldcoordinates
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import CSVLoader


from dotenv import load_dotenv
load_dotenv()

class VectorStoreBuilder:
    def __init__(self, csv_path:str, persist_directory:str="chroma_db"):
        self.csv_path = csv_path
        self.persist_directory = persist_directory
        self.embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    def build_and_save_vector_store(self):
        loader = CSVLoader(file_path=self.csv_path, encoding='utf-8')
        documents = loader.load()
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        docs = text_splitter.split_documents(documents)
        vectorstore = Chroma.from_documents(documents=docs, embedding=self.embeddings, persist_directory=self.persist_directory)
        vectorstore.persist()
        return vectorstore
     
    def load_vector_store(self):
        return Chroma(persist_directory=self.persist_directory, embedding_function=self.embeddings)