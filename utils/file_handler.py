import os,hashlib
import sys

# 注入项目根目录
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if root not in sys.path:
    sys.path.insert(0, root)
from utils.logger_handler import logger
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader,TextLoader 


# 获取文件的md5的十六进制字符串
def get_file_md5_hex(file_path:str)->str:
    if not os.path.exists(file_path):
        logger.error(f"[md5计算]文件{file_path}不存在")
        return 
    if not os.path.isfile(file_path):
        logger.error(f"[md5计算]路径{file_path}不是文件")
        return 
    md5_obj = hashlib.md5()
    chunk_size = 4096
    try:
        with open(file_path,"rb") as f:
            while chunk:=f.read(chunk_size):
                md5_obj.update(chunk)
            md5_hex = md5_obj.hexdigest()
            return md5_hex
    except Exception as e:
        logger.error(f"[md5计算]计算文件{file_path}的md5值失败，{str(e)}")
        return 


# 返回文件夹内的文件列表（允许的文件后缀）
def listdir_with_allowed_type(path:str,allowed_types:tuple[str]):
    files = []

    if not os.path.isdir(path):
        logger.error(f"[文件列表]路径{path}不是文件夹")
        return allowed_types
    
    for file in os.listdir(path):
        if file.endswith(allowed_types):
            files.append(os.path.join(path,file))

    return tuple(files)

def pdf_loader(file_path:str, password:str=None)->list[Document]:
    return PyPDFLoader(file_path, password).load()

def txt_loader(file_path:str)->list[Document]:
    return TextLoader(file_path, encoding="utf-8").load()

