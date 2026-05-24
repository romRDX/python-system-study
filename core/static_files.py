import os


# =====================================================
# MIME TYPES
# =====================================================
#
# Define como o navegador interpreta o conteúdo.
#
mime_types = {
    ".html": "text/html",
    ".js": "application/javascript",
    ".css": "text/css",
    ".pdf": "application/pdf",
    ".png": "image/png",
    ".jpg": "image/jpeg"
}


# =====================================================
# EXTENSÕES DE TEXTO
# =====================================================
#
# Esses arquivos:
# - podem usar encode/decode
#
text_extensions = [
    ".html",
    ".js",
    ".css"
]



def get_static_file(path):


    # ================================================
    # PATH INVÁLIDO
    # ================================================
    #
    # Se router não resolver:
    # retorna 404
    #
    if path is None:

        return {
            "status": 404,
            "content_type": "text/html",
            "content": b"<h1>404 Not Found</h1>"
        }



    # ================================================
    # CAMINHO FÍSICO
    # ================================================
    #
    # react.js
    # ↓
    # public/react.js
    #
    file_path = f"public/{path}"

    print("File path:", file_path)



    # ================================================
    # ARQUIVO NÃO EXISTE
    # ================================================
    #
    if not os.path.exists(file_path):

        return {
            "status": 404,
            "content_type": "text/html",
            "content": b"<h1>404 Not Found</h1>"
        }



    # ================================================
    # EXTENSÃO DO ARQUIVO
    # ================================================
    #
    extension = os.path.splitext(file_path)[1]



    # ================================================
    # MIME TYPE
    # ================================================
    #
    content_type = mime_types.get(
        extension,
        "application/octet-stream"
    )



    # ================================================
    # LEITURA DE TEXTO
    # ================================================
    #
    # HTML/CSS/JS
    #
    if extension in text_extensions:

        with open(file_path, "r", encoding="utf-8") as file:

            content = file.read().encode()



    # ================================================
    # LEITURA BINÁRIA
    # ================================================
    #
    # PDF/imagens/etc
    #
    else:

        with open(file_path, "rb") as file:

            content = file.read()



    # ================================================
    # RESPONSE DATA
    # ================================================
    #
    return {
        "status": 200,
        "content_type": content_type,
        "content": content
    }