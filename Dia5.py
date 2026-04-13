import subprocess

# 1. Crear archivo
with open("archivo.txt", "w") as f:
    f.write("Hola, Dia 5 EFRAIN")

print("Archivo creado")

# 2. Hash
resultado = subprocess.run(
    ["openssl", "dgst", "-sha256", "archivo.txt"],
    capture_output=True,
    text=True
)

print("HASH:", resultado.stdout)

with open("hash.txt", "w") as f:
    f.write(resultado.stdout)

# 3. Cifrado
subprocess.run([
    "openssl", "enc", "-aes-256-cbc",
    "-salt",
    "-in", "archivo.txt",
    "-out", "archivo.enc",
    "-pass", "pass:1234",
    "-pbkdf2"
])

# 4. Claves
subprocess.run(["openssl", "genrsa", "-out", "clave_privada.pem", "2048"])
subprocess.run(["openssl", "rsa", "-in", "clave_privada.pem", "-pubout", "-out", "clave_publica.pem"])

# 5. Firma
subprocess.run([
    "openssl", "dgst", "-sha256",
    "-sign", "clave_privada.pem",
    "-out", "firma.bin",
    "archivo.txt"
])
