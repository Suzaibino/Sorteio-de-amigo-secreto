Sorteio de amigo secreto usando Python 3 e bibliotecas padrão (random, os)

Funcionalidades:
- Realiza o sorteio automaticamente;
- Garante que ninguém tire a si mesmo ou pessoas repetidas;
- Gera um arquivo .txt individual para cada participante.

----------------------------------------------------------------

Como funciona:
1. A lista de participantes é embaralhada
2. Cada pessoa recebe como amigo secreto o próximo nome da lista
3. O último participante tira o primeiro (ciclo fechado)
4. Um arquivo .txt é gerado para cada pessoa com o resultado

----------------------------------------------------------------

Estrutura dos arquivos gerados:

resultado_sorteio/
├── amigo_do_ana.txt
├── amigo_do_joao.txt
├── amigo_do_maria.txt

Cada arquivo contém apenas a informação do respectivo participante.

----------------------------------------------------------------

Como usar:

1. Clone ou copie o repositório:

git clone https://github.com/seu-usuario/amigo-secreto-python.git

2. Edite a lista de participantes no arquivo sorteio.py:

participantes = [
    "Ana",
    "João",
    "Maria",
    "Carlos"
]

3. Execute o script: python sorteio.py

----------------------------------------------------------------

Regras:
- É necessário no mínimo 2 participantes.
- Os nomes devem ser únicos.
- Os arquivos são sobrescritos caso o sorteio seja executado novamente.

----------------------------------------------------------------

Exemplo de saída:
Olá, Ana!
Seu amigo secreto é: João

