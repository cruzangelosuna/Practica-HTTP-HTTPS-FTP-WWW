import socket

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

print("Conectando al servidor...")

cliente.connect(("127.0.0.1", 8080))

print("Conexión TCP establecida.")

peticion = "GET / HTTP/1.1\r\nHost: localhost\r\n\r\n"

cliente.sendall(peticion.encode())

respuesta = cliente.recv(4096).decode()

print("Respuesta del servidor:")
print(respuesta)

cliente.close()
