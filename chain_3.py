from langchain_community.llms import Ollama 
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

model1 = Ollama(
    model = "gemma2:2b"
)
model2 = Ollama(
    model="gemma2:2b"
)
template1 = PromptTemplate(
    template="generate short notes on the topic \n {text}",
    input_variables=["text"]
)
template2 = PromptTemplate(
    template="Generate quiz questions on the following text \n {text}",
    input_variables=["text"]
)
final_template = PromptTemplate(
    template="Merge the provided notes and quiz questions into single formated document. \n notes: {notes} \n quiz questions : {questions}.",
    input_variables=["notes","questions"]
)
parser = StrOutputParser()

parallel_chain = RunnableParallel(
    {
        "notes":template1|model1|parser,
        "questions":template2|model2|parser
    }
)

merge_chain = final_template|model1|parser
chain = parallel_chain|merge_chain

text = """Linear Regression"""
result = chain.invoke({"text":text})
print(result)