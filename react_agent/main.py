# https://www.youtube.com/@rajkkapadia/videos - Raj Kapadia
# https://www.youtube.com/watch?v=u772oTNStmU

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langgraph.prebuilt import create_react_agent

import config

from current_date_tool import CurrentDateTool
from weather_tool import WeatherTool
from serper_tool import SerperSearchTool

current_date_tool = CurrentDateTool()
weather_tool = WeatherTool(
    api_key=config.OPEN_WEATHER_API_KEY
)
serper_tool = SerperSearchTool(
    api_key=config.SERPER_API_KEY
)

tools = []

tools.append(current_date_tool)
tools.append(weather_tool)
tools.append(serper_tool)

model = ChatOpenAI(
    model=config.OPENAI_MODEL,
    api_key=config.OPENAI_API_KEY
)

agent = create_react_agent(
    model=model,
    tools=tools
)

chunks = agent.stream({
    "messages": [
        SystemMessage(content="You are a helpful assistant. Do not assume information not provided."),
        HumanMessage(content="What's the date today?"),

    ]
})

output = []
for chunk in chunks:
    output.append(chunk)
    print(chunk)
    print('---')


# Print the content of the last chunk
if 'agent' in output[-1] and 'messages' in output[-1]['agent']:
    last_message = output[-1]['agent']['messages'][-1]
    if isinstance(last_message, AIMessage):
        print(last_message.content)
    else:
        print("Last message is not an AIMessage.")
else:
    print("No valid content found in the last output chunk.")