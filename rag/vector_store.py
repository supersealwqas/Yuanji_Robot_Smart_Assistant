import sys
import os

# 注入项目根目录
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if root not in sys.path:
    sys.path.insert(0, root)

from langchain_chroma import Chroma
from utils.config_handler import chroma_config
from model.factory import embed_model
from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils.path_tool import get_abs_path
from utils.file_handler import pdf_loader,txt_loader,listdir_with_allowed_type,get_file_md5_hex
from utils.logger_handler import logger
from langchain_core.documents import Document

class VectorStoreService:
    def __init__(self):
        self.vector_store = Chroma(
            persist_directory=chroma_config["persist_directory"],
             collection_name=chroma_config["collection_name"],
             embedding_function=embed_model
            )

        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=chroma_config["chunk_size"],
            chunk_overlap=chroma_config["chunk_overlap"],
            separators=chroma_config["separators"],
            length_function=len
        )

    def get_retriever(self):
        return self.vector_store.as_retriever(
            search_kwargs={"k": chroma_config["k"]}
        )
    
    def load_document(self):
        """
        从数据文件夹内读取数据文件，转为向量存入向量数据库
        要计算文件的MD5做去重
        :return: None
        """
        def check_md5_hex(md5_for_check: str):
            if not os.path.exists(get_abs_path(chroma_config["md5_hex_store"])):  
                open(get_abs_path(chroma_config["md5_hex_store"]),"w",encoding="utf-8").close()
                return False
            with open(get_abs_path(chroma_config["md5_hex_store"]),"r",encoding="utf-8") as f:
                for line in f.readlines():
                    if md5_for_check == line.strip():
                        return True
                return False
        
        def save_md5_hex(md5_for_save: str):
            with open(get_abs_path(chroma_config["md5_hex_store"]),"a",encoding="utf-8") as f:
                f.write(md5_for_save + "\n")
        
        def get_file_documents(file_path:str):
            if file_path.endswith(".txt"):
                return txt_loader(file_path)
            elif file_path.endswith(".pdf"):
                return pdf_loader(file_path)
            else:
                return []
        
        allowed_file_path: list[str] = listdir_with_allowed_type(
            get_abs_path(chroma_config["data_path"]),
            tuple(chroma_config["allow_konwledge_file_type"])
            )
        for file_path in allowed_file_path:
            md5_hex = get_file_md5_hex(file_path)
            if check_md5_hex(md5_hex):
                logger.info(f"[加载知识库]{file_path}内容已存在知识库内，跳过")
                continue

            try:
                
                documents: list[Document] = get_file_documents(file_path)
                if not documents:
                    logger.warning(f"[加载知识库]{file_path}内容为空，跳过")
                    continue
                chunks: list[Document] = self.spliter.split_documents(documents)
                if not chunks:
                    logger.warning(f"[加载知识库]{file_path}切分后内容为空，跳过")
                    continue
                self.vector_store.add_documents(chunks)
                save_md5_hex(md5_hex)
                logger.info(f"[加载知识库]{file_path}内容已成功存入向量数据库")
            except Exception as e:
                logger.error(f"[加载知识库]{file_path}加载失败，{str(e)}",exc_info=True)
                continue
if __name__ == "__main__":
    vector_store_service = VectorStoreService()
    vector_store_service.load_document()
    retriever = vector_store_service.get_retriever()
    res = retriever.invoke("机器人为什么会迷路？")
    for r in res:
        print(r.page_content)
        print("-"*20)