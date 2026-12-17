import os
from dotenv import load_dotenv
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from tools import scrape_url, web_search
load_dotenv()

template = """You are a precise research agent. Answer the following questions as best you can. You have access to the following tools:

{tools}

Use the following format strictly:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

CRITICAL RULE:
- NEVER output both Action and Final Answer in the same response!
- Either call a tool OR provide the Final Answer, but NOT both.

Question: {input}
Thought:{agent_scratchpad}"""

prompt = PromptTemplate.from_template(template)

llm = ChatOpenAI(model="gpt-5.4-mini", temperature=0)


def build_search_agent():
    search_tools = [web_search]
    agent = create_react_agent(
        llm, 
        search_tools,
        prompt)

    return AgentExecutor(
        agent=agent,
        tools=search_tools,
        verbose=True,
        handle_parsing_errors="Check your format and ensure Action and Action Input are correctly structured.",
        max_iterations=3,
    )


def build_reader_agent():
    reader_tools = [scrape_url]
    agent = create_react_agent(
    llm,
    reader_tools,
    prompt)

    return AgentExecutor(
        agent=agent,
        tools=reader_tools,
        verbose=True,
        handle_parsing_errors="Check your format and ensure Action and Action Input are correctly structured.",
        max_iterations=3,
    )


# --- Chains ---
writer_prompt = PromptTemplate.from_template(
    """You are a senior research analyst and technical writer. Write a detailed, highly factual research report on: '{topic}'.

Use the following context:
{research}

Requirements:
- Organize with clear headings (Overview, Profile, Statistics/Rankings, Key Milestones, Career Impact, References).
- Use in-text citations wherever facts, dates, or records are stated.
- Avoid vague generic statements; focus on verifiable facts and stats.
"""
)

reviser_prompt = PromptTemplate.from_template(
    """You are a master editor. Enhance and revise the initial research report using the Critic's Feedback.

Topic: {topic}

INITIAL REPORT:
{initial_report}

CRITIC FEEDBACK:
{feedback}

RAW RESEARCH CONTEXT:
{research}

Instructions:
1. Address ALL specific criticisms and recommendations made by the Critic.
2. Ensure in-text citations are properly linked.
3. Remove redundant phrasing and improve structural flow.
4. Output ONLY the refined, polished final research report.
"""
)

critic_prompt = PromptTemplate.from_template(
    """You are a critical reviewer evaluating a research report.

Report:
{report}

Provide:
1. Overall Score out of 10.
2. Key Strengths.
3. Specific Areas to Improve.
4. Actionable recommendations for the writer to revise the report.
"""
)

writer_chain = writer_prompt | llm | StrOutputParser()
reviser_chain = reviser_prompt | llm | StrOutputParser()
critic_chain = critic_prompt | llm | StrOutputParser()