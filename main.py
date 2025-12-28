import asyncio, os

async def handle_client(reader:asyncio.StreamReader, writer:asyncio.StreamWriter):
    try:
        data = await reader.read(1024)
        message = data.decode()
        request_line = message.splitlines()[0]
        method, path, _ = request_line.split()

        response = ( #Default response
            "HTTP/1.1 404 Not Found\r\n"
            "Content-Type: text/plain\r\n"
            "\r\n"
            "Not Found"
        )

        if path == "/page1":
            with open("page1.html", "r", encoding="utf-8") as file:
                html_content = file.read()
            response = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/html\r\n"
                f"Content-Length: {len(html_content.encode("utf-8"))}\r\n"
                "\r\n"
                f"{html_content}"
            )

        elif path == "/page2":
            with open("page2.html", "r", encoding="utf-8") as file:
                html_content = file.read()
            response = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/html\r\n"
                f"Content-Length: {len(html_content.encode("utf-8"))}\r\n"
                "\r\n"
                f"{html_content}"
            )

        writer.write(response.encode("utf-8")) #Sending response
        await writer.drain()
    except Exception as e:
        print("Error handle client:", e)
    finally:
        writer.close()
        await writer.wait_closed()

async def main():
    server = await asyncio.start_server(handle_client, "127.0.0.1", 9000) #Starting server
    addr = server.sockets[0].getsockname()
    print(f"Serving on {addr}")
    async with server:
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())