from langgraph.graph import StateGraph, START, END
from langchain_core.messages import SystemMessage

from src.states.state import State
from src.llm.model import get_model
from src.memory.memory import get_memory

_model = None

def _get_model():
    global _model
    if _model is None:
        _model = get_model()
    return _model


def _build_system_prompt(file_content: str | None, file_type: str | None) -> str:
    """
    Monta o prompt conforme o contexto atual.
    """
    base = (
        "Você é SmartDoc AI, um assistente inteligente e conversacional. "
        "Responda sempre em português, de forma clara, direta e natural.\n\n"
    )

    if file_type == "pdf" and file_content:
        return (
            base
            + "O usuário carregou um documento PDF. "
            + "Use o conteúdo abaixo como base principal para suas respostas. "
            + "Responda perguntas, faça resumos, destaque pontos importantes, "
            + "compare trechos ou qualquer outra análise que for solicitada.\n\n"
            + "--- CONTEÚDO DO DOCUMENTO ---\n"
            + file_content
            + "\n--- FIM DO DOCUMENTO ---"
        )
    elif file_type == "image":
        return (
            base
            + "O usuário carregou uma imagem que está sendo enviada junto a esta mensagem. "
            + "Analise-a com atenção e responda ao que for pedido: descrição, "
            + "extração de texto, identificação de objetos, análise de gráficos, etc."
        )
    else:
        return (
            base
            + "Você pode conversar sobre qualquer assunto. "
            + "Caso o usuário mencione querer analisar um documento ou imagem, "
            + "informe de forma simpática que ele pode carregá-lo pela barra lateral "
            + "e que você estará pronto para ajudar assim que o arquivo chegar. "
            + "Não invente conteúdo de documentos que não foram enviados."
        )


def make_chat_node(file_content: str | None, file_type: str | None):
    """
    Cria o nó responsável por chamar o modelo.
    """
    def chat_node(state: State) -> dict:
        model = _get_model()
        messages = list(state["messages"])
        system_text = _build_system_prompt(file_content, file_type)
        full_messages = [SystemMessage(content=system_text)] + messages
        response = model.invoke(full_messages)
        return {"messages": [response]}

    return chat_node


def build_graph(file_content: str | None = None, file_type: str | None = None):
    """
    Constrói o grafo usando o contexto do arquivo atual
    """
    memory = get_memory()  

    chat_node = make_chat_node(file_content, file_type)

    builder = StateGraph(State)
    builder.add_node("chat", chat_node)
    builder.add_edge(START, "chat")
    builder.add_edge("chat", END)

    graph = builder.compile(checkpointer=memory)
    return graph
