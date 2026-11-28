
from cryptography.fernet import Fernet
from pathlib import Path

# 1. Criar pasta do laboratorio
pasta = Path("log_passwrd")
pasta.mkdir(exist_ok=True)

# 2. Gerar e salvar chave criptografica
chave = Fernet.generate_key()

with (pasta / "chave.key").open("xb") as arquivo:
    arquivo.write(chave)

f = Fernet(chave)

# 3. Dados ficticios
login = b"username@fiction!"
senha = b"ficticio!@#$0909"

# 4. Criptografar os dados
login_enc = f.encrypt(login)
senha_enc = f.encrypt(senha)

# 5. Salvar arquivos criptografados
with (pasta / "login.txt.enc").open("xb") as arquivo:
    arquivo.write(login_enc)

with (pasta / "senha.txt.enc").open("xb") as arquivo:
    arquivo.write(senha_enc)

# 6. Criar mensagem educacional
mensagem = """
========================================
    LABORATORIO DE CIBERSEGURANCA
========================================

Os dados ficticios foram criptografados.

Algoritmo utilizado: Fernet.
Tipo: Criptografia simetrica.

Para recuperar os dados, execute
o arquivo descriptografia.py.

Projeto exclusivamente educacional.
========================================
"""

(pasta / "LEIA ISSO.txt").write_text(
    mensagem, encoding="utf-8"
)

# 7. Resultado
print("[+] Login criptografado!")
print("[+] Senha criptografada!")
print("[+] Chave salva!")
print("[+] LEIA ISSO.txt criado!")
print("[+] Laboratorio concluido!")
