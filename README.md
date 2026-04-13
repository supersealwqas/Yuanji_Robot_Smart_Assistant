# 渊迹牌扫地机器人智能助手 | Yuanji Robot Smart Assistant

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![LangChain](https://img.shields.io/badge/Framework-LangChain-green.svg)
![LangGraph](https://img.shields.io/badge/Architecture-LangGraph-orange.svg)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red.svg)

本项目是一款基于 **RAG (Retrieval-Augmented Generation)** 与 **智能体 (Agent)** 技术深度定制的家庭扫地机器人售后智能顾问。它不仅能够精准解答维护与故障问题，更能通过“动态场景感知”技术，自动化生成个性化的设备维护报告。

---

## 🚀 核心架构与逻辑

本项目采用 **LangGraph** 作为核心控制引擎，通过自定义中间件实现了高度灵活的对话状态管理与 Prompt 动态切换。

### 业务流程概览

```mermaid
graph TD
    A[用户输入] --> B{意图识别}
    B -- 普通咨询 --> C[RAG 知识库检索]
    B -- 报告生成 --> D[调用 fill_context_for_report]
    D --> E[中间件记录 Runtime Context]
    E --> F[触发 @dynamic_prompt 切换]
    C --> G[结合上下文生成回复]
    F --> H[融合气象/外部数据生成报告]
    G --> I[Streamlit 流式输出]
    H --> I
```

---

## ✨ 亮点特性

### 1. 🧠 动态场景感知 (Dynamic Scene Awareness)
通过 **LangGraph Runtime Context** 机制，当系统识别到用户需要“生成报告”时，会自动注入报告生成场景的 Prompt 模板。这种设计避免了在 System Message 中堆砌冗长的指令，降低了模型的幻觉率。

### 2. 🛡️ 智能中间件机制 (Middleware Stack)
系统内置三层中间件，确保运行过程透明、可控：
- **`@monitor_tool`**: 实时监控工具调用的入参、出参及异常，并自动更新 Agent 运行时上下文。
- **`@before_model`**: 在大模型推理前记录状态，方便全链路 Debug。
- **`@dynamic_prompt`**: 零延迟切换系统指令集，实现“千人千面”的回复逻辑。

### 3. 🔍 高精度 RAG 引擎
基于 **Chroma** 向量数据库，实现了对扫地机器人保养手册、故障代码表的精准语义检索。支持 PDF 与 TXT 格式的多样化文档加载，并内置 MD5 去重校验机制，确保知识库的唯一性。

### 4. 🛠️ 多维工具箱
- `rag_summarize`: 智能化提取知识库要点。
- `get_weather`: 获取地理位置关联的天气，用于提供气候相关的保养建议。
- `fetch_external_data`: 对接模拟外部系统，获取清洁频率及耗材寿命数据。

---

## 📂 项目结构

```bash
├── agent/                  # 智能体核心
│   ├── react_agent.py      # Agent 运行逻辑 & 交互接口
│   └── tools/              # 工具定义与中间件逻辑
├── rag/                    # RAG 检索服务
│   ├── vector_store.py     # Chroma 数据库管理 (索引构建/维护)
│   └── rag_service.py      # 检索逻辑封装
├── model/                  # 模型工厂 (多模型后端适配)
├── prompts/                # 提示词库 (System/Report 模板分离)
├── data/                   # 本地知识文档 (PDF/TXT)
├── config/                 # YAML 动态配置
├── utils/                  # 全局工具类 (日志、路径、文件处理)
├── app.py                  # Streamlit 前端应用
└── .env                    # 环境变量 (API Keys)
```

---

## 🛠️ 快速开始

### 1. 基础环境
确保安装 Python 3.9+，执行以下命令安装依赖：
```bash
pip install -r requirements.txt
```

### 2. 配置秘钥
复制并配置 `.env` 文件：
```env
# 阿里百炼平台配置
QWEN_API_KEY=your_key
QWEN_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
DASHSCOPE_API_KEY=your_key
```

### 3. 数据初始化
将文档放入 `data/` 目录，执行向量索引构建：
```bash
python rag/vector_store.py
```

### 4. 启动服务
```bash
streamlit run app.py
```

---

## 💡 交互示例

| 用户输入 | 预期效果 | 涉及技术 |
| :--- | :--- | :--- |
| **"刷头转不动了怎么办？"** | 输出故障排查步骤 | RAG 检索 + 手册问答 |
| **"我这里明天会下雨吗？"** | 获取天气并给出潮湿环境建议 | `get_weather` 工具调用 |
| **"帮我生成一份我的保养报告"** | 整合天气、地理位置及历史数据 | 动态 Prompt 切换 + 多工具融合 |

---

## ⚠️ 开发注意事项
- **配置一致性**：请确保 `config/settings.yaml` 中的 `collection_name` 与已有索引保持一致。
- **日志查看**：所有工具调用和模型交互记录均保存在 `logs/` 文件夹下，建议开发阶段开启 `DEBUG` 级别日志。

---
*Created with ❤️ by Yuanji Robot Team*
