from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_core.messages import HumanMessage
from PIL import Image
from src.graph.graph_builder import build_graph
from src.loaders.pdf_loader import load_pdf
from src.loaders.image_loader import load_image_as_message


icon = image = Image.open("src/assets/icon.png")

# CONFIGURAÇÃO DA PÁGINA
st.set_page_config(
    page_title="SmartDoc AI",
    page_icon=icon,
    layout="centered"
)


col1, col2 = st.columns([1, 5])

with col1:
    st.image("src/assets/icon.png", width=80)

with col2:
    st.title("SmartDoc AI")
    st.caption("Converse, analise PDFs e imagens com IA em tempo real.")


# SESSION STATE
if "messages" not in st.session_state:           st.session_state.messages             = []
if "thread_id" not in st.session_state:          st.session_state.thread_id            = "user_session_1"
if "file_content" not in st.session_state:       st.session_state.file_content         = None
if "file_type" not in st.session_state:          st.session_state.file_type            = None
if "last_uploaded_name" not in st.session_state: st.session_state.last_uploaded_name   = None

# FUNÇÃO DE RESPOSTA
def responder(question: str, file_content=None, file_type=None):
    """
    Envia a pergunta ao grafo e exibe a resposta em streaming.
    """
    if file_type == "image" and file_content is not None:
        try:
            file_content.seek(0)
            human_msg = load_image_as_message(file_content, question)
        except Exception:
            human_msg = HumanMessage(content=question)
    else:
        human_msg = HumanMessage(content=question)

    graph = build_graph(
        file_content=file_content if file_type == "pdf" else None,
        file_type=file_type,
    )

    config = {
        "configurable": {
            "thread_id": st.session_state.thread_id
        }
    }

    def token_generator():
        for chunk, _ in graph.stream(
            {"messages": [human_msg]},
            config=config,
            stream_mode="messages",
        ):
            if hasattr(chunk, "content") and chunk.content:
                yield chunk.content

    with st.chat_message("assistant"):
        full_response = st.write_stream(token_generator())

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": full_response
        }
    )


# SIDEBAR
with st.sidebar:

    st.header("📎 Carregar Arquivo")
    st.caption("Suporte a PDF e imagens (JPG, PNG, WEBP)")

    uploaded_file = st.file_uploader(
        "Escolha um arquivo",
        type=["pdf", "jpg", "jpeg", "png", "webp"],
        key="file_uploader"
    )

    if uploaded_file is None:
        st.session_state.file_content = None
        st.session_state.file_type = None
        st.session_state.last_uploaded_name = None

    if st.button("🗑️ Limpar arquivo e histórico"):

        for key in [
            "messages",
            "file_content",
            "file_type",
            "last_uploaded_name"
        ]:
            st.session_state[key] = [] if key == "messages" else None

        if "file_uploader" in st.session_state:
            del st.session_state["file_uploader"]

        # Reinicia a memória do LangGraph
        st.session_state.thread_id = f"session_{id(st.session_state)}"

        st.rerun()

    # Processamento do arquivo
    if uploaded_file is not None:

        if ( uploaded_file is not None and (
        uploaded_file.name != st.session_state.last_uploaded_name
        or st.session_state.file_content is None)
        ):

            st.session_state.last_uploaded_name = uploaded_file.name
            ext = uploaded_file.name.split(".")[-1].lower()

            if ext == "pdf":

                with st.spinner("Extraindo texto do PDF..."):
                    pdf_text = load_pdf(uploaded_file)

                st.session_state.file_content = pdf_text
                st.session_state.file_type = "pdf"

                st.success(
                    f"✅ PDF pronto! ({len(pdf_text)} caracteres)"
                )


            elif ext in ["jpg", "jpeg", "png", "webp"]:

                st.session_state.file_content = uploaded_file
                st.session_state.file_type = "image"

                st.success("✅ Imagem pronta!")


        if st.session_state.file_type == "pdf":

            with st.expander("Ver prévia do texto"):
                p = st.session_state.file_content
                st.text(
                    p[:500] + "..."
                    if len(p) > 500
                    else p
                )

        elif st.session_state.file_type == "image":
            try:
                st.session_state.file_content.seek(0)
                st.image(
                    st.session_state.file_content,
                    caption=uploaded_file.name,
                    width="stretch"
                )

            except Exception:
                pass

    st.divider()

    st.markdown("**Recursos implementados**")

    st.markdown("""
Mini projeto desenvolvido com tecnologias voltadas para IA Generativa,
memória conversacional e processamento multimodal.

Autor: Luiz Felipe Antunes
""")


# HISTÓRICO
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# CHAT INPUT
question = st.chat_input("Digite uma pergunta...")

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    responder(
        question,
        file_content=st.session_state.file_content,
        file_type=st.session_state.file_type,
    )