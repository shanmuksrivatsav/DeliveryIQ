from langchain_groq import ChatGroq
from config import GROQ_API_KEY, GROQ_MODEL

llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model=GROQ_MODEL,
    temperature=0
)

response = llm.invoke(
    "Introduce yourself as DeliveryIQ, an AI-powered "
    "delivery operations intelligence assistant in two sentences."
)

print(response.content)