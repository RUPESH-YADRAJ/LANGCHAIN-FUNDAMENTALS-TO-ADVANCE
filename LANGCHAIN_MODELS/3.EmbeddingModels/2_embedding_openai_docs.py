from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = OpenAIEmbeddings(model ='text-embedding-3-large', dimensions = 32)

documents = [
  "Kathmandu is the capital of Nepal.",
  "Nepal is a beautiful country.",
  "Nepal is a developing country."
]
result = embeddings.embed_documents(documents)

print(str(result))