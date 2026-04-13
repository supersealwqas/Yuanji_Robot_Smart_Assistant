"""
总结服务类：
1. 接收用户提问
2. 搜索参考资料
3. 总结参考资料
4. 返回总结
"""
import sys
import os
# 注入项目根目录
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if root not in sys.path:
    sys.path.insert(0, root)

from rag.vector_store import VectorStoreService
from utils.prompt_loader import load_rag_summarize_prompts
from model.factory import chat_model
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.documents import Document
from utils.config_handler import rag_config


def print_prompt(prompt):
    print("-"*20)
    print(prompt.to_string())
    print("-"*20)
    return prompt

class RagSummarizeService:
    def __init__(self):
        self.vector_store_service = VectorStoreService()
        self.retriever = self.vector_store_service.get_retriever()
        self.prompt_text = load_rag_summarize_prompts()
        self.prompt_template = PromptTemplate(
            input_variables=["input","context"],
            template=self.prompt_text
        )

        self.model = chat_model
        self.chain =self._init_chain()


    def _init_chain(self):
        return self.prompt_template | print_prompt | self.model | StrOutputParser()
        # return self.prompt_template | self.model | StrOutputParser()

    def retriever_docs(self,query:str)->list[Document]:
        return self.retriever.invoke(query)
    

    def rag_summarize(self,input:str):
        context_docs = self.retriever_docs(input)
        context = ""
        conter = 0
        for doc in context_docs:
            conter += 1
            context += f"【参考资料 {conter}】：\n{doc.page_content}\n参考元数据：{doc.metadata}\n\n"
            
        return self.chain.invoke({"input":input,"context":context})

if __name__ == "__main__":
    rag_summarize_service = RagSummarizeService()
    print(rag_summarize_service.rag_summarize("机器人被卡住怎么办"))
