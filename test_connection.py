
from config import get_llm

llm = get_llm()

response = llm.invoke(
    "Explain what a network troubleshooting agent does in one sentence."
)

print("OpenAI connection successful!")
print(response.content)
