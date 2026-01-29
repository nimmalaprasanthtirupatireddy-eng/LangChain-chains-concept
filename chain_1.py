from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

model = Ollama(
    model="gemma2:2b",
)
template = PromptTemplate(
    template="Write a 5 bullet points for \n {topic}",
    input_variables=['topic']
)
parser = StrOutputParser()

chain = template|model|parser
result = chain.invoke({"topic":"Linear Regression"})
print(result)