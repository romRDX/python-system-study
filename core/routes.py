# =====================================================
# ROTAS AMIGÁVEIS DA APLICAÇÃO
# =====================================================
#
# rota HTTP
# ↓
# arquivo físico
#
routes = {
    "/web": "web.html",
    "/react": "react.html",
    "/livro": "sample.pdf"
}


def resolve_route(path):


    # ================================================
    # STATIC FILES
    # ================================================
    #
    # SOMENTE rotas começando com:
    #
    # /file/
    #
    # terão acesso direto aos arquivos.
    #
    if path.startswith("/file/"):

        return path.replace("/file/", "")



    # ================================================
    # APP ROUTES
    # ================================================
    #
    if path in routes:

        return routes[path]



    # ================================================
    # ROOT DEFAULT
    # ================================================
    #
    if path == "/":

        return "index.html"



    # ================================================
    # ROTA NÃO ENCONTRADA
    # ================================================
    #
    return None