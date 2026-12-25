import socket

with socket.socket() as server:
    server.bind(("127.0.0.1", 9999))
    server.listen(1)
    print("Waiting for connection...")

    client, address = server.accept()
    with client:
        print("Connected to", address)

        while True:
            message = client.recv(1024).decode()
            if not message or message.lower() == "bye":
                print("Chat ended")
                break
            print("Client:", message)

            reply = ""
            while not reply:
                reply = input("You: ").strip()
            client.sendall(reply.encode())
            if reply.lower() == "bye":
                break
