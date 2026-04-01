from typing import List

from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq   # ✅ changed
from langchain_tavily import TavilySearch


class Source(BaseModel):
    """Schema for a source used by the agent"""
    url: str = Field(description="The URL of the source")


class AgentResponse(BaseModel):
    """Schema for agent response with answer and sources"""
    answer: str = Field(description="The agent's answer to the query")
    sources: List[Source] = Field(
        default_factory=list,
        description="List of sources used to generate the answer"
    )


# ✅ Replace OpenAI with Groq
# llm = ChatGroq(
#     model="llama3-70b-8192",   # or mixtral-8x7b-32768
#     temperature=0
# )

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

tools = [TavilySearch()]

agent = create_agent(
    model=llm,
    tools=tools
)


# tools = [TavilySearch()]

# agent = create_agent(
#     model=llm,
#     tools=tools,
#     response_format=AgentResponse
# )


# tools = [TavilySearch()]

# agent = create_agent(
#     model=llm,
#     tools=tools,
#     response_format=AgentResponse
# )






def main():
    print("Hello from LangChain Groq Agent!")

    # result = agent.invoke(
    #     {
    #         "messages": [
    #             HumanMessage(
    #                 content="search for 3 job postings for an AI engineer using LangChain in the Bay Area on LinkedIn and list their details"
    #             )
    #         ]
    #     }
    # )




    # result = agent.invoke({
    # "messages": [
    #     {
    #         "role": "system",
    #         "content": "You can only use TavilySearch tool for web search."
    #     },
    #     {
    #         "role": "user",
    #         "content": "search for 3 job postings..."
    #         }
    #     ]
    # })



    result = agent.invoke({
    "messages": [
        {
            "role": "system",
            "content": "You can only use TavilySearch tool for web search."
        },
        {
            "role": "user",
            "content": """
        Search for 10 Python developer jobs using LangChain in the Bay Area.

        Return ONLY JSON:
        {
        "jobs": [
            {
            "title": "",
            "company": "",
            "location": "",
            "source": ""
            }
        ]
        }
        """
                }
            ]
        })

    final_message = result["messages"][-1].content

    import json
    try:
        print(json.dumps(json.loads(final_message), indent=2))
    except:
        print(final_message)

    print(result)


if __name__ == "__main__":
    main()