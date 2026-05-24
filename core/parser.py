def parse_request(decoded_data):


    # ================================================
    # REQUEST VAZIA
    # ================================================
    #
    # Algumas conexões podem chegar:
    # - vazias
    # - incompletas
    # - inválidas
    #
    if not decoded_data.strip():

        return None



    # ================================================
    # SEPARA TODAS AS LINHAS HTTP
    # ================================================
    #
    # Exemplo:
    #
    # GET /react HTTP/1.1
    # Host: localhost:3000
    # User-Agent: Chrome
    #
    lines = decoded_data.split("\n")



    # ================================================
    # REQUEST SEM LINHAS
    # ================================================
    #
    if len(lines) == 0:

        return None



    # ================================================
    # REQUEST LINE
    # ================================================
    #
    # Primeira linha:
    #
    # GET /react HTTP/1.1
    #
    request_line = lines[0].strip()

    print("Request line:", request_line)



    # ================================================
    # SPLIT DA REQUEST LINE
    # ================================================
    #
    # [
    #   "GET",
    #   "/react",
    #   "HTTP/1.1"
    # ]
    #
    parts = request_line.split(" ")



    # ================================================
    # REQUEST INVÁLIDA
    # ================================================
    #
    if len(parts) < 2:

        return None



    # ================================================
    # MÉTODO HTTP
    # ================================================
    #
    # GET
    #
    method = parts[0]



    # ================================================
    # PATH/ROTA
    # ================================================
    #
    # /react
    #
    path = parts[1]



    # ================================================
    # HEADERS HTTP
    # ================================================
    #
    # Vamos transformar:
    #
    # Host: localhost:3000
    #
    # em:
    #
    # {
    #   "Host": "localhost:3000"
    # }
    #
    headers = {}



    # ================================================
    # ITERA SOBRE AS LINHAS APÓS A REQUEST LINE
    # ================================================
    #
    # lines[1:]
    #
    # ignora a primeira linha
    #
    for line in lines[1:]:



        # ============================================
        # REMOVE ESPAÇOS/QUEBRAS
        # ============================================
        #
        cleaned_line = line.strip()



        # ============================================
        # LINHA VAZIA
        # ============================================
        #
        # HTTP usa linha vazia para separar:
        # - headers
        # - body
        #
        if cleaned_line == "":

            continue



        # ============================================
        # HEADER INVÁLIDO
        # ============================================
        #
        # Header válido precisa possuir:
        #
        # :
        #
        if ":" not in cleaned_line:

            continue



        # ============================================
        # SPLIT HEADER
        # ============================================
        #
        # Host: localhost:3000
        #
        # vira:
        #
        # key = Host
        # value = localhost:3000
        #
        key, value = cleaned_line.split(":", 1)



        # ============================================
        # REMOVE ESPAÇOS EXTRAS
        # ============================================
        #
        headers[key.strip()] = value.strip()



    # ================================================
    # REQUEST FINAL PARSEADA
    # ================================================
    #
    return {
        "method": method,
        "path": path,
        "headers": headers
    }