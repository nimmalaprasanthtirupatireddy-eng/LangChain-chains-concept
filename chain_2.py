from langchain_community.llms import Ollama 
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

model = Ollama(
    model='gemma2:2b'
)
template1 = PromptTemplate(
    template="write a detailed report on \n {topic}",
    input_variables=['topic']
)
template2 = PromptTemplate(
    template="write 5 line summary on following text \n {text}",
    input_variables=['text']
)
parser = StrOutputParser()
chain = template1|model|parser|template2|model|parser
result = chain.invoke({"topic":"Linear regression"})
print(result)