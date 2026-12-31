from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

## initialize the llm 
llm = ChatGoogleGenerativeAI(model = "gemini-3.1-flash-lite", temperature = 0.7)

# Create a prompt template
prompt = PromptTemplate(
  input_variables = ['topic'],
  template = "Suggest a catchy blog title about {topic}"
)

# Define the input

topic = input("Enter a topic")


# Format the prompt manualy using prompt template
formatted_prompt = prompt.format(topic=topic)

# call the llm directly
blog_title = llm.invoke(formatted_prompt)

# print the output
print("generated Blog Title:", blog_title.text)