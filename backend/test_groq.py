from app.llm.groq_client import llm

response = llm.invoke("Say Hello")

print(response.content)
