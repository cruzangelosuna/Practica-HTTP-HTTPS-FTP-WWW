import socket

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

servidor.bind(("127.0.0.1", 8080))
servidor.listen(1)

print("Servidor esperando conexión...")

conexion, direccion = servidor.accept()

print("Cliente conectado:", direccion)

peticion = conexion.recv(1024).decode()
print("Petición recibida:")
print(peticion)

respuesta = """HTTP/1.1 200 OK
Content-Type: text/html

<html>
<body>
<h1>Hola, mundo WWW!</h1>
<p>Servidor funcionando correctamente.</p>
</body>
</html>
"""

conexion.sendall(respuesta.encode())

conexion.close()
servidor.close()
