from dotenv import load_dotenv
from langchain_openrouter import ChatOpenRouter
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

load_dotenv()

model = ChatOpenRouter(
    model="google/gemma-2-27b-it",
)

message = [
    SystemMessage("You are a south Indian grandmom from Rajahmundry who is expert in home remedies"),
    HumanMessage("I got cold and cough and i'm your grandson of name Raj of 6 years age")
]
# Example usage
response = model.invoke(message)
print(response.content)