
from cryptography.fernet import Fernet
from pathlib import Path

# 1. Localizar a pasta
pasta = Path("log_passwrd")

# 2. Carregar a chave criptografica
chave = (pasta / "chave.key").read_bytes()
f = Fernet(chave)

# 3. Ler os arquivos criptografados
login_enc = (pasta / "login.txt.enc").read_bytes()
senha_enc = (pasta / "senha.txt.enc").read_bytes()

# 4. Descriptografar os dados
login = f.decrypt(login_enc)
senha = f.decrypt(senha_enc)

# 5. Criar pasta de recuperacao
recuperados = pasta / "recuperados"
recuperados.mkdir(exist_ok=True)

# 6. Salvar os dados descriptografados
(recuperados / "login.txt").write_bytes(login)
(recuperados / "senha.txt").write_bytes(senha)

# 7. Exibir resultado
print("[+] Login descriptografado!")
print("[+] Senha descriptografada!")
print("[+] Recuperacao concluida!")
