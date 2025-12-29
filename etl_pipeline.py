usuarios = [
    {"id": 1, "nome": "Ana", "conta": "12345-6", "cartao": "**** 4321"},
    {"id": 2, "nome": "Carlos", "conta": "98765-4", "cartao": "**** 8765"},
    {"id": 3, "nome": "Mariana", "conta": "45678-9", "cartao": "**** 1122"}
]
def gerar_mensagem(usuario):
    return (
        f"Olá {usuario['nome']}! 👋\n"
        f"Sua conta {usuario['conta']} está ativa e "
        f"seu cartão final {usuario['cartao']} já pode ser usado.\n"
        "Obrigado por confiar no nosso banco!"
    )
mensagens = []

for usuario in usuarios:
    mensagem = gerar_mensagem(usuario)
    mensagens.append({
        "id": usuario["id"],
        "nome": usuario["nome"],
        "mensagem": mensagem
    })

import csv
import os

os.makedirs("data", exist_ok=True)

with open("data/mensagens_geradas.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.DictWriter(
        arquivo,
        fieldnames=["id", "nome", "mensagem"]
    )
    escritor.writeheader()
    escritor.writerows(mensagens)

print("Tudo pronto! Arquivo criado com sucesso 🎉")

