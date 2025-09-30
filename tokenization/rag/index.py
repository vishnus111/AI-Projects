from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharecterTextSplitter

pdf_path = Path(__file__).parent / "nodejs.pdf"


#load this file in  pyhton program
loader = PyPDFLoader(file_path=pdf_path)
docs = loader.load()

#Split hte doca inot smaller chunks

text_splitter = RecursiveCharecterTextSplitter(
    chunk_size=1000,
    chunk_overlap=400
)
chunks = text_splitter.split_documents(documents=docs)