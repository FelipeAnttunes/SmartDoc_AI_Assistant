from langchain_openai import ChatOpenAI
import os

def get_model():
    """
    Cria o modelo com streaming habilitado.
    """
    api_key = os.getenv("OPENAI_API_KEY")
 
    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY não encontrada!\n"
            "Crie um arquivo .env na raiz do projeto com:\n"
        )

    model = ChatOpenAI(
        model="gpt-4o-mini",          
        temperature=0.7,               
        streaming=True,                
        openai_api_key=api_key,
    )
    return model
