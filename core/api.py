import json
import time



# =====================================================
# BASE SIMULADA DE USUÁRIOS
# =====================================================
#
# Simulando algo parecido com:
# - banco
# - entidade
# - model
#
users = [
    {
        "id": 1,
        "name": "Rômullo"
    },
    {
        "id": 2,
        "name": "Filipe"
    }
]



def handle_api_route(path):


    # ================================================
    # API TIME
    # ================================================
    #
    # GET /api/time
    #
    if path == "/api/time":

        data = {
            "timestamp": time.time()
        }

        return {
            "status": 200,
            "content_type": "application/json",
            "content": json.dumps(data).encode()
        }



    # ================================================
    # API USERS LIST
    # ================================================
    #
    # GET /api/users
    #
    if path == "/api/users":

        return {
            "status": 200,
            "content_type": "application/json",
            "content": json.dumps(users).encode()
        }



    # ================================================
    # API USER BY ID
    # ================================================
    #
    # GET /api/users/1
    # GET /api/users/2
    #
    if path.startswith("/api/users/"):



        # ============================================
        # EXTRAI ID DA URL
        # ============================================
        #
        # /api/users/1
        #
        # vira:
        #
        # 1
        #
        user_id_text = path.replace("/api/users/", "")

        print("User ID text:", user_id_text)



        # ============================================
        # VALIDA SE É NÚMERO
        # ============================================
        #
        if not user_id_text.isdigit():

            return {
                "status": 400,
                "content_type": "application/json",
                "content": json.dumps({
                    "error": "Invalid user id"
                }).encode()
            }



        # ============================================
        # CONVERTE STRING -> INT
        # ============================================
        #
        user_id = int(user_id_text)

        print("User ID:", user_id)



        # ============================================
        # BUSCA USUÁRIO
        # ============================================
        #
        for user in users:

            if user["id"] == user_id:

                return {
                    "status": 200,
                    "content_type": "application/json",
                    "content": json.dumps(user).encode()
                }



        # ============================================
        # USER NÃO ENCONTRADO
        # ============================================
        #
        return {
            "status": 404,
            "content_type": "application/json",
            "content": json.dumps({
                "error": "User not found"
            }).encode()
        }



    # ================================================
    # API NÃO ENCONTRADA
    # ================================================
    #
    return None