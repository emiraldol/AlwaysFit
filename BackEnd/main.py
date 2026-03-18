from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

model = OllamaLLM(model="llama3.1")


template = """
You are a professional gym trainer. 
User Profile:
- Name: {name}
- Age: {age}
- Goals: {fitness_goals}

Based on the above information, create a personalized workout plan. 
Include exercises, sets, reps, and rest periods.
"""

prompt = ChatPromptTemplate.from_template(template)

chain = prompt | model


result = chain.invoke({
    "name": "John", 
    "age": "30", 
    "fitness_goals": "lose weight and build muscle"
})

print(result)