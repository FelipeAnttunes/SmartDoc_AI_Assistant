import base64
from langchain_core.messages import HumanMessage

def load_image_as_message(file, user_question: str) -> HumanMessage:
    """
    Converte uma imagem em uma HumanMessage multimodal.
    """
    image_bytes = file.read()
    image_b64 = base64.b64encode(image_bytes).decode("utf-8")

    filename = file.name.lower()
    if filename.endswith(".png"):
        media_type = "image/png"
    elif filename.endswith((".jpg", ".jpeg")):
        media_type = "image/jpeg"
    elif filename.endswith(".webp"):
        media_type = "image/webp"
    else:
        media_type = "image/jpeg"  

    message = HumanMessage(
        content=[
            {
                "type": "image_url",
                "image_url": {
                    "url": f"data:{media_type};base64,{image_b64}",
                    "detail": "high",  
                },
            },
            {
                "type": "text",
                "text": user_question,
            },
        ]
    )
    return message
