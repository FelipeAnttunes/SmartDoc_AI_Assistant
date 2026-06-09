import fitz  # PyMuPDF — importado como 'fitz'

def load_pdf(file) -> str:
    """
    Extrai o texto de um PDF carregado pelo usuário.
    """
    doc = fitz.open(stream=file.read(), filetype="pdf")

    all_text = []
    for page_num, page in enumerate(doc, start=1):
        text = page.get_text()
        if text.strip():  # Ignora páginas em branco
            all_text.append(f"[Página {page_num}]\n{text}")

    doc.close()

    if not all_text:
        return "Nenhum texto encontrado neste PDF (pode ser um PDF de imagens)."

    return "\n\n".join(all_text)
