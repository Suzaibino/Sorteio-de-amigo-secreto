import random
import os

# Utiliza a lista de participantes como parâmetro para começar o sorteio.


def sorteio_amigo_secreto(nomes):
    # Realiza o sorteio embaralhando a lista de participantes e adicionando em um dicionário 'pessoa:amigo',
    if len(nomes) < 2:
        # Caso a lista possua menos de 2 participantes, retorna erro.
        raise ValueError("É necessário pelo menos 2 participantes.")

    random.shuffle(nomes)

    resultado = {}

    for i in range(len(nomes)):
        pessoa = nomes[i]
        amigo = nomes[(i + 1) % len(nomes)]
        resultado[pessoa] = amigo

    return resultado

# Gera arquivos .txt com o resultado do sorteio, sendo necessário somente enviar o arquivo para as pessoas.


def gerar_arquivos(resultado, pasta="resultado_sorteio"):
    os.makedirs(pasta, exist_ok=True)

    for pessoa, amigo in resultado.items():
        arquivo = f"amigo_do_{pessoa.lower()}.txt"
        caminho = os.path.join(pasta, arquivo)

        with open(caminho, "w", encoding="utf-8") as f:
            f.write(
                f"Olá, {pessoa}!\n"
                f"Seu amigo secreto é: {amigo}\n"
            )


# Altere a lista com o nome dos participantes
participantes = [
    "exemplo1",
    "exemplo2",
    "exemplo3"
]

resultado = sorteio_amigo_secreto(participantes)
gerar_arquivos(resultado)

print("Sorteio realizado com sucesso!")
