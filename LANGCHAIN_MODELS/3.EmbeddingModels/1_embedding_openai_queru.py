from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = OpenAIEmbeddings(model = "text-embedding-3-large", dimensions = 34)

result = embeddings.embed_query("Hello, How are you?")
print(str(result))