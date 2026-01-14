from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, AgentType
from langchain.tools import Tool
from core.models import Business, ToolDefinition
from .rag_service import search_knowledge

def build_dynamic_agent(business_obj: Business):
    """
    Builds a dynamic LangChain agent based on the Business configuration.
    """
    llm = ChatOpenAI(
        model=business_obj.model_name,
        temperature=business_obj.temperature
    )

    # 1. Fetch business-specific tools from the global registry
    tools = []
    for tool_def in business_obj.tools.all():
        # In a real scenario, tool_def.function_key would map to actual Python functions
        # For this architecting phase, we'll create placeholders or use simple logic
        tools.append(Tool(
            name=tool_def.name,
            func=lambda x, key=tool_def.function_key: f"Executing {key} with input: {x}",
            description=tool_def.description
        ))

    # 2. Inject the Business-Specific RAG Tool
    rag_tool = Tool(
        name="knowledge_base",
        func=lambda q: "\n".join(search_knowledge(business_obj.id, q)),
        description="Source of truth for business-specific information. Use this to answer questions about the company."
    )
    tools.append(rag_tool)

    # 3. Initialize Agent with System Prompt
    system_prompt = business_obj.system_prompt
    
    agent = initialize_agent(
        tools,
        llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True,
        agent_kwargs={
            "prefix": system_prompt
        }
    )

    return agent
