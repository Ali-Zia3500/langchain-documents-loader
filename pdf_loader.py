from langchain_community.documents_loaders import PyPDFLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv


load_dotenv()
model = ChatOpenAI()
parser = StrOutputParser()
prompt = PromptTemplate(
    template='Create a Summary from the text \n {text}',
    input_variables=['text']
)


loader = PyPDFLoader('dl-curriculum.pdf')

docs = loader.load()

chain = prompt | model | parser

result = chain.invoke({'text':docs.page_content})

print(result)


print(docs)