import sys
import os

# 注入项目根目录
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if root not in sys.path:
    sys.path.insert(0, root)

from rag.rag_service import RagSummarizeService
from langchain_core.tools import tool
import random
from utils.config_handler import agent_config
from utils.path_tool import get_abs_path
from utils.logger_handler import logger

external_data = {}
user_ids = ["1001","1002","1003","1004","1005","1006","1007","1008","1009","1010"]
month_arr =["2025-01","2025-02","2025-03","2025-04","2025-05","2025-06","2025-07","2025-08","2025-09","2025-10","2025-11","2025-12"]
rag = RagSummarizeService()

@tool(description="""
    根据用户提问，从向量数据库中检索相关信息，并进行总结
    :param query: 用户提问
    :return: 总结后的信息
    """)
def rag_summarize(query:str)->str:
    return rag.rag_summarize(query)



@tool(description="""
    根据城市名称获取天气信息
    :param city: 城市名称
    :return: 天气信息
    """)
def get_weather(city:str)->str:
    return f"{city}天气晴朗，气温26摄氏度，空气湿度50%，南风1级，AQI指数21，空气质量优，最近六小时降雨概率极低。"

@tool(description="""
    获取用户所在城市的名称，以纯字符串形式返回
    :return: 城市名称
    """)
def get_user_location()->str:
    return random.choice(["北京","上海","广州","深圳"])

@tool(description="""
    获取用户id，以纯字符串形式返回
    :return: 用户id
    """)
def get_user_id()->str:
    return random.choice(user_ids)

@tool(description="""
    获取当前月份，以纯字符串形式返回
    :return: 当前月份
    """)
def get_current_month()->str:
    return random.choice(month_arr)

def generate_external_data():
    """
    {
    "user_id": {
    "month": {"特征":"xxx"},
    "month": {"特征":"xxx"},
    "month": {"特征":"xxx"}
    },
    "user_id": {
    "month": {"特征":"xxx"},
    "month": {"特征":"xxx"},
    "month": {"特征":"xxx"}
    },
    }
    "用户ID","特征","清洁效率","耗材","对比","时间"
    """
    if not external_data:
        external_data_path = get_abs_path(agent_config["external_data_path"])
        if not os.path.exists(external_data_path):
            raise FileNotFoundError(f"[获取外部数据]{external_data_path}文件不存在")
        with open(external_data_path,"r",encoding="utf-8") as f:
            for line in f.readlines()[1:]:
                line = line.strip()
                if not line:
                    continue
                user_id,feature,cleaning_efficiency,consumables,comparison,time = line.replace('"','').split(",")
                if user_id not in external_data:
                    external_data[user_id] = {}
                external_data[user_id][time] = {
                    "特征":feature,
                    "清洁效率":cleaning_efficiency,
                    "耗材":consumables,
                    "对比":comparison
                }
    


@tool(description="""
    从外部系统中获取指定用户在指定月份的使用记录，以纯字符串形式返回，如果未检索到，返回空字符串
    :param user_id: 用户id
    :param month: 月份
    :return: 使用记录
    """)
def fetch_external_data(user_id:str,month:str)->str:
    generate_external_data()
    try:
        return external_data[user_id][month]
    except KeyError as e:
        logger.warning(f"[fetch_external_data]未能检索到用户{user_id}在{month}的使用记录")
        return ""

# @tool(description="无入参，无返回值，调用后触发中间件自动为报告的场景动态注入上下文信息，为后续提示词切换提供上下文信息")
@tool(description="用户需要生成使用报告的时候调用，无入参，无返回值，调用后触发中间件自动为报告的场景动态注入上下文信息，为后续提示词切换提供上下文信息")
def fill_context_for_report()->str:
    return "[fill_context_for_report]工具已调用"




if __name__ == "__main__":
    # print(rag_summarize("机器人被卡住怎么办"))
    # generate_external_data()
    print(fetch_external_data("1001","2025-01"))