Multi-Task Text Processing with Ollama & LangChain

This project demonstrates how to generate notes and quiz questions from text in parallel using multiple LLM chains and merge the results into a formatted document. The implementation uses LangChain’s RunnableParallel with Ollama LLM.


Here you can found pdf of this chains:
C:\Users\nimma\OneDrive\Desktop\Chains\LangChain-chains-concept\Chains in LangChain.pdf


Features

Generate short notes from a given text

Generate quiz questions from the same text

Merge notes and quiz questions into a single formatted document

Uses parallel execution to speed up multi-task processing

Easy to extend to additional tasks

📦 Requirements

Python 3.10+

Install dependencies:

pip install langchain langchain-community


Ollama API / local Ollama model access

Make sure you have the gemma2:2b model installed and configured

🔹 How It Works

Two models (model1 and model2) are used for parallel tasks:

model1: generate notes

model2: generate quiz questions

Prompt templates define the tasks:

template1 → Notes

template2 → Quiz questions

RunnableParallel executes both tasks simultaneously, improving efficiency.

The final template merges results into a single document.

Output parser (StrOutputParser) converts LLM responses to string.

<!-- 🔹 Code Example
from langchain_community.llms import Ollama 
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

# Initialize models
model1 = Ollama(model="gemma2:2b")
model2 = Ollama(model="gemma2:2b")

# Define task prompts
template1 = PromptTemplate(
    template="Generate short notes on the topic:\n{text}",
    input_variables=["text"]
)
template2 = PromptTemplate(
    template="Generate quiz questions on the following text:\n{text}",
    input_variables=["text"]
)

# Merge template
final_template = PromptTemplate(
    template="Merge the provided notes and quiz questions into a single formatted document.\nNotes: {notes}\nQuiz Questions: {questions}",
    input_variables=["notes","questions"]
)

# Output parser
parser = StrOutputParser()

# Parallel execution
parallel_chain = RunnableParallel(
    {
        "notes": template1 | model1 | parser,
        "questions": template2 | model2 | parser
    }
)

# Merge results
merge_chain = final_template | model1 | parser
chain = parallel_chain | merge_chain

# Input text
text = """Linear Regression"""

# Run the chain
result = chain.invoke({"text": text})
print(result) -->

🔹 Sample Output
Notes:
- Linear regression models the relationship between input and output variables.
- It predicts a continuous target variable based on one or more input features.
- Commonly uses least squares to fit the best line.

Quiz Questions:
1. What does linear regression predict?
2. What method is commonly used to fit a linear regression model?
3. What type of variables does linear regression work with?

🔹 Benefits

Executes multiple LLM tasks simultaneously

Easy to add more parallel tasks

Output is structured and ready for reports or study material

🔹 Future Improvements

Add dynamic task selection based on user input

Integrate with FastAPI / Streamlit for a web interface

Save results to PDF or JSON automatically

Support different LLM models for each task

📌 Notes

Make sure gemma2:2b is downloaded and accessible in Ollama

Requires Python >= 3.10 due to LangChain async/parallel execution