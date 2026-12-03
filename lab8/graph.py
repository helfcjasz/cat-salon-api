import json
import os
from datetime import date
from typing import Annotated, TypedDict

from dotenv import load_dotenv
from langchain_core.messages import AIMessage, SystemMessage, ToolMessage
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from langgraph.types import interrupt
from pathlib import Path

KNOWLEDGE_FILE = Path(__file__).parent / "knowledge.md"

from lab8.guard import check_promt_inj
from lab8.tools import ALL_TOOLS, get_all_visits

load_dotenv()

SENSITIVE_TOOLS = {"create_visit", "delete_visit"}

llm = ChatOpenAI(model="openrouter/free", api_key= os.getenv("OPENROUTER_API_KEY"), base_url="https://openrouter.ai/api/v1").bind_tools(ALL_TOOLS)


class AgentState(TypedDict):
    messages: Annotated[list, add_messages]
    context: str
    blocked: bool
    approved: bool

def check_input(state: AgentState)->dict:
    if check_promt_inj(state["messages"][-1].content):
        return{
            "blocked": True,
            "messages": [AIMessage(content="ха ха, я захищений від твого prompt injection")]
        }
    return {"blocked": False}


def load_visits(state: AgentState) -> dict:
    knowledge = KNOWLEDGE_FILE.read_text(encoding="utf-8") if KNOWLEDGE_FILE.exists() else ""
    try:
        visits = json.dumps(get_all_visits(), ensure_ascii=False)
    except Exception as error:
        visits = f"помилка доступу: {error}"

    context = f"База знань салону:\n{knowledge}\n\nАктуальні записи з бази:\n{visits}"
    return {"context": context} 


def req_to_llm(state: AgentState) -> dict:
    system = SystemMessage(
        content=(
            f"Ти AI-адміністратор кото-салону «Мейн-Мур». Сьогодні {date.today().isoformat()}. "
            "Відповідай українською, стисло і по суті. "
            "Для запису, видалення візиту або перевірки вільних годин використовуй інструменти. "
            f"Актуальні записи з бази:\n{state['context']}"
            "Для запису, видалення візиту, перевірки вільних годин та збереження/читання нотаток про котів "
            "ОБОВ'ЯЗКОВО викликай відповідні інструменти. Не пиши, що нотатку збережено, без виклику cat_memory. "
        )
    )
    prompt = [system, *state["messages"]]
    response = llm.invoke(prompt)
    return {"messages": [response]}


def human_confirmation(state: AgentState) -> dict:
    tool_calls = state["messages"][-1].tool_calls
    if interrupt(tool_calls):
        return{"approved": True}

    cancelled = [ToolMessage(content="скасовано адміном", tool_call_id=tc["id"]) for tc in tool_calls]
    return {"approved": False, "messages": cancelled}


def after_check(state: AgentState) -> str:
    return END if state["blocked"] else "load_visits"


def after_req_to_llm(state: AgentState) -> str:
    tool_calls = state["messages"][-1].tool_calls
    if not tool_calls:
        return END
    if any(tc["name"] in SENSITIVE_TOOLS for tc in tool_calls):
        return "human_confirmation"
    return "tools"

def after_confirmation(state: AgentState) -> str:
    return "tools" if state["approved"] else "req_to_llm"


builder = StateGraph(AgentState)


nodes = [check_input, load_visits, req_to_llm, human_confirmation]
for node in nodes:
    builder.add_node(node)

builder.add_node("tools", ToolNode(ALL_TOOLS))

builder.add_edge(START, "check_input")
builder.add_conditional_edges("check_input", after_check)
builder.add_edge("load_visits", "req_to_llm")
builder.add_conditional_edges("req_to_llm", after_req_to_llm)
builder.add_conditional_edges("human_confirmation", after_confirmation)
builder.add_edge("tools", "req_to_llm")

graph = builder.compile(checkpointer=MemorySaver())

