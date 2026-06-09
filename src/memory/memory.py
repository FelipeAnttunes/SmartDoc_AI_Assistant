
# Persistência da memória da conversa
from langgraph.checkpoint.memory import MemorySaver

_memory = MemorySaver()

def get_memory() -> MemorySaver:
    """Retorna a instância única do MemorySaver."""
    return _memory