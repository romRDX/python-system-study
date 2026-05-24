import socket

from core.parser import parse_request
from core.static_files import get_static_file
from core.response import build_response
from core.routes import resolve_route
from core.api import handle_api_route


server_socket = socket.socket()

server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server_socket.bind(("127.0.0.1", 3000))

server_socket.listen()

print("Servidor escutando na porta 3000...")


while True:

    client_socket, client_address = server_socket.accept()

    print("Cliente conectado:", client_address)



    # =================================================
    # RECEBE REQUEST
    # =================================================
    #
    request_data = client_socket.recv(1024)

    decoded_data = request_data.decode()

    print(decoded_data)



    # =================================================
    # PARSE REQUEST
    # =================================================
    #
    request = parse_request(decoded_data)

    if request is None:

        client_socket.close()

        continue


    print("Parsed request:", request)



    # =================================================
    # API ROUTES
    # =================================================
    #
    # /api/*
    #
    api_response = handle_api_route(request["path"])



    # =================================================
    # API ENCONTRADA
    # =================================================
    #
    if api_response is not None:

        response = build_response(
            api_response["status"],
            api_response["content_type"],
            api_response["content"]
        )

        client_socket.send(response)

        client_socket.close()

        continue



    # =================================================
    # APP ROUTES
    # =================================================
    #
    resolved_path = resolve_route(request["path"])

    print("Resolved path:", resolved_path)



    # =================================================
    # STATIC FILES
    # =================================================
    #
    file_response = get_static_file(resolved_path)



    # =================================================
    # BUILD RESPONSE
    # =================================================
    #
    response = build_response(
        file_response["status"],
        file_response["content_type"],
        file_response["content"]
    )



    # =================================================
    # ENVIA RESPONSE
    # =================================================
    #
    client_socket.send(response)

    client_socket.close()