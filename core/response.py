def build_response(status, content_type, content):


    # ================================================
    # STATUS TEXT
    # ================================================
    #
    status_texts = {
        200: "OK",
        400: "Bad Request",
        404: "Not Found"
    }


    status_text = status_texts.get(status, "OK")



    # ================================================
    # HEADERS HTTP
    # ================================================
    #
    headers = (
        f"HTTP/1.1 {status} {status_text}\r\n"
        f"Content-Type: {content_type}\r\n"
        f"\r\n"
    ).encode()



    # ================================================
    # RESPONSE FINAL
    # ================================================
    #
    return headers + content