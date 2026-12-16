
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Initialize model
model = ChatOpenAI(model="gpt-4o-mini")

# Create prompt template
prompt = ChatPromptTemplate.from_template(
    "Answer the following question in simple terms: {question}"
)

# Create RunnableSequence
chain = prompt | model | StrOutputParser()

# Three different prompts
questions = [
    "What is Artificial Intelligence?",
    "What is LangChain and why is it useful?",
    "What is LangSmith and how does it help developers?"
]

# Execute all prompts in one run
for i, question in enumerate(questions, start=1):
    print(f"\n{'='*50}")
    print(f"PROMPT {i}: {question}")
    print(f"{'='*50}")

    answer = chain.invoke({"question": question})

    print("ANSWER:")
    print(answer)

print("\nAll prompts executed successfully!")
