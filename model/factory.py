from abc import ABC,abstractmethod
from typing import Optional
from langchain_core.embeddings import Embeddings
from langchain_community.chat_models.tongyi import BaseChatModel
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.chat_models.tongyi import ChatTongyi

import sys
import os
# 注入项目根目录
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if root not in sys.path:
    sys.path.insert(0, root)
from utils.config_handler import rag_config

class BaseModelFactory(ABC):
    @abstractmethod
    def generator(self)->Optional[Embeddings | BaseChatModel]:
        pass
    
class ChatModrlFactory(BaseModelFactory):
    def generator(self)->Optional[BaseChatModel]:
        return ChatTongyi(model = rag_config["chat_model_name"])
    
class EmbeddingFactory(BaseModelFactory):
    def generator(self)->Optional[Embeddings]:
        return DashScopeEmbeddings(model = rag_config["embedding_model_name"])

chat_model = ChatModrlFactory().generator()
embed_model = EmbeddingFactory().generator()

if __name__ == "__main__":
    print(chat_model)
    print(embed_model)