# Mini Python Web Server

Minimal HTTP web server implemented manually using Python sockets.

This project was built for educational purposes with focus on understanding low-level web fundamentals, HTTP internals, static file serving, routing, and basic REST API concepts without using frameworks such as Flask or FastAPI.

---

# Features

- TCP socket server
- Manual HTTP request parsing
- HTTP headers parsing
- Static file serving
- MIME type handling
- Friendly application routes
- JSON API responses
- Dynamic API routes
- HTTP status codes
- Modular architecture and separation of concerns

---

# Tech Stack

- Python 3
- Native `socket` module
- Native filesystem handling
- Native JSON handling

No external dependencies or frameworks.

---

# Project Structure

```txt
project/
│
├── server.py
│
├── core/
│   ├── api.py
│   ├── parser.py
│   ├── response.py
│   ├── routes.py
│   └── static_files.py
│
├── public/
│   ├── index.html
│   ├── react.html
│   ├── react.js
│   └── sample.pdf