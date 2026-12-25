import socket

with socket.socket() as client:
    client.connect(("127.0.0.1", 9999))
    print("Connected to server. Type bye to quit.")

    while True:
        message = ""
        while not message:
            message = input("You: ").strip()
        client.sendall(message.encode())
        if message.lower() == "bye":
            break

        reply = client.recv(1024).decode()
        if not reply or reply.lower() == "bye":
            print("Chat ended")
            break
        print("Server:", reply)
