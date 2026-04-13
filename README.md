# 🔐 Proyecto: Script de Seguridad Automatizado

## 📌 Descripción

Este proyecto consiste en el desarrollo de un script en Python que implementa procesos básicos de criptografía utilizados en el mundo real. El objetivo es demostrar cómo proteger información mediante técnicas como hashing, cifrado y firma digital.

---

## ⚙️ Funcionalidades

El script realiza automáticamente las siguientes operaciones:

1. 📄 **Creación de archivo**

   * Genera un archivo de texto llamado `archivo.txt` con contenido de ejemplo.

2. 🧬 **Generación de hash (SHA-256)**

   * Calcula la huella digital del archivo.
   * Se guarda en el archivo `hash.txt`.

3. 🔐 **Cifrado (AES-256)**

   * Protege el archivo utilizando cifrado simétrico.
   * Genera el archivo cifrado `archivo.enc`.

4. 🔑 **Generación de claves RSA**

   * Crea una clave privada (`clave_privada.pem`)
   * Genera su clave pública (`clave_publica.pem`)

5. ✍️ **Firma digital**

   * Firma el archivo original usando la clave privada.
   * Genera el archivo `firma.bin`.

---

## 🛡️ Importancia de cada proceso

* **Hash (SHA-256):** Permite verificar la integridad del archivo. Si el archivo cambia, el hash cambia completamente.
* **Cifrado (AES-256):** Protege la confidencialidad de la información.
* **Firma digital (RSA):** Garantiza autenticidad e integridad del archivo.

Estos procesos son utilizados en:

* Protocolos HTTPS
* Sistemas bancarios
* Aplicaciones seguras
* Certificados digitales

---

## ▶️ Cómo ejecutar el proyecto

### Requisitos:

* Python instalado
* OpenSSL instalado y funcionando en la terminal

### Pasos:

1. Abrir la terminal en la carpeta del proyecto
2. Ejecutar el script:

```
python script_seguridad.py
```

---

## 📁 Archivos generados

* `archivo.txt` → Archivo original
* `hash.txt` → Hash SHA-256 del archivo
* `archivo.enc` → Archivo cifrado
* `clave_privada.pem` → Clave privada RSA
* `clave_publica.pem` → Clave pública RSA
* `firma.bin` → Firma digital del archivo

---

## ⚠️ Nota importante

La contraseña utilizada en el cifrado fue definida dentro del script para facilitar la ejecución. En un entorno real, esta debería manejarse de forma segura.

---

## 🎯 Conclusión

Este proyecto demuestra la aplicación práctica de la criptografía en la seguridad de la información, integrando múltiples técnicas en un solo proceso automatizado. Representa una base sólida para el desarrollo de habilidades en ciberseguridad.

---
