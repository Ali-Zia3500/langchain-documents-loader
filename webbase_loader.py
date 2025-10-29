from langchain_community.document_loaders  import WebBaseLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()


# url='https://www.yorksj.ac.uk/study/postgraduate/research-degrees/apply/examples-of-research-proposals/',
# loader = WebBaseLoader(url)

loader = WebBaseLoader(
    web_paths=['link1','link2',"link3"]
)



docs = loader.load()


model = ChatOpenAI()

parser = StrOutputParser()

prompt = PromptTemplate(
    template='Answer the following question \n {question} from the following text - \n {text}',
    input_variables=['question','text']
)

chain = prompt | model | parser

result = chain.invoke({'question':'Hello Give the Details of the product','text':docs[0].page_content})

print(result)


print(len(docs[0].page_content))