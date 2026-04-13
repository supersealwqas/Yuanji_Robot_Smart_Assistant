import sys
import os

# 注入项目根目录以支持绝对导入
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if root not in sys.path:
    sys.path.insert(0, root)

import yaml
from dotenv import load_dotenv
from utils.path_tool import get_abs_path

# 加载 .env 环境变量
load_dotenv(get_abs_path(".env"))


def load_rag_config(config_path:str=get_abs_path("config/rag.yml"),encoding:str="utf-8"):
    """加载RAG配置文件"""
    with open(config_path,"r",encoding=encoding) as f:
        return yaml.load(f,Loader=yaml.FullLoader)

def load_chroma_config(config_path:str=get_abs_path("config/chroma.yml"),encoding:str="utf-8"):
    """加载Chroma配置文件"""
    with open(config_path,"r",encoding=encoding) as f:
        return yaml.load(f,Loader=yaml.FullLoader)

def load_prompts_config(config_path:str=get_abs_path("config/prompts.yml"),encoding:str="utf-8"):
    """加载Prompts配置文件"""
    with open(config_path,"r",encoding=encoding) as f:
        return yaml.load(f,Loader=yaml.FullLoader)

def load_agent_config(config_path:str=get_abs_path("config/agent.yml"),encoding:str="utf-8"):
    """加载Agent配置文件"""
    with open(config_path,"r",encoding=encoding) as f:
        return yaml.load(f,Loader=yaml.FullLoader)

rag_config=load_rag_config()
chroma_config=load_chroma_config()
prompts_config=load_prompts_config()
agent_config=load_agent_config()

if __name__ == "__main__":
    print(rag_config)
    print(rag_config["chat_model_name"])
