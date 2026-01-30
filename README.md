# python-quiz-game
Um jogo de perguntas e respostas desenvolvido em Python focado em testar conhecimentos básicos da linguagem. Inclui sistema de pontuação e validação de respostas

# 💡 Quiz de Programação em Python

Um projeto interativo de linha de comando (CLI) que desafia o usuário com perguntas fundamentais sobre a linguagem Python. Este projeto foi desenvolvido para praticar conceitos básicos de lógica e interação com o usuário.

## 🚀 Funcionalidades

- **Interatividade:** O jogo pergunta se o usuário deseja iniciar a partida.
- **Validação:** Converte as entradas para letras minúsculas (`.lower()`), garantindo que a resposta seja aceita mesmo se o usuário digitar com Caps Lock ligado.
- **Sistema de Pontuação:** Calcula o desempenho final em porcentagem (%).
- **Feedback em tempo real:** Informa imediatamente se o jogador acertou ou errou a questão.

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**

## 🎮 Como Jogar

1. Certifique-se de ter o Python instalado.
2. Baixe o arquivo `quiz_game.py`
3. Abra o terminal na pasta do arquivo e execute:
   ```bash
   quiz_game.py
4. Responda "sim" para iniciar e divirta-se!

🧠 Lógica do Projeto
O fluxo do programa segue uma estrutura condicional simples e direta:
Início: Solicita permissão para começar.Processamento: Verifica cada resposta usando estruturas if/else.
Cálculo: Incrementa a variável score a cada acerto.
Saída: Exibe a porcentagem final de acertos utilizando a fórmula:
{Pontuação} =({acertos}/{total de perguntas}) \times 100
