from agent.react_agent import ReactAgent

agent = ReactAgent()
for chunk in agent.execute_stream("机器人被卡住怎么办"):
    print(chunk,end="",flush=True)