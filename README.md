# Jogo da Velha (Solo) com IA

Este projeto é uma implementação do clássico Jogo da Velha em Python, utilizando a biblioteca `tkinter` para a interface gráfica. O jogo é projetado para um único jogador, que compete contra uma inteligência artificial (IA) com nível de dificuldade ajustável.

O código é estruturado de forma clara, separando a lógica de negócio (regras do jogo e IA) da interface do usuário (GUI).

## 👨‍💻 Autores

* **João Vicente Burin Souza**
* **Cauã de Godoy Araujo**

---

## ✨ Funcionalidades

* **Interface Gráfica Intuitiva:** Criada com `tkinter`, fornecendo um tabuleiro 3x3 de botões clicáveis.
* **Jogador vs. Máquina (PvE):** O jogador (sempre "X") joga contra o computador (sempre "O").
* **IA com Dificuldade Ajustável:** A IA não é invencível. Ela possui uma probabilidade de fazer uma jogada estratégica ou uma jogada aleatória ("burra").
* **Feedback Visual:**
    * O status do jogo é exibido (ex: "Sua vez", "Máquina está 'pensando'...", "Você venceu!").
    * O "X" do jogador é azul e o "O" da máquina é vermelho.
    * O tabuleiro é travado enquanto a IA "pensa" para evitar cliques duplicados.
* **Reiniciar Jogo:** Um botão permite que o jogador reinicie a partida a qualquer momento.

---

## 🤖 Como a IA Funciona

A característica central deste projeto é a sua IA. A dificuldade é controlada pela variável `NIVEL_DIFICULDADE` na classe `JogoDaVelhaLogica` (definida como `0.7` ou 70% no código).

Em cada turno da IA, ela decide se fará uma jogada inteligente ou uma jogada aleatória:

**1. Jogada Inteligente (70% de chance):**
A IA segue uma hierarquia de regras:
* **Regra 1 (Vencer):** Procura por uma jogada que a faça ganhar imediatamente.
* **Regra 2 (Bloquear):** Se não puder vencer, procura por uma jogada que impeça o jogador de ganhar.
* **Regra 3 (Estratégia - Centro):** Se o centro (`[1][1]`) estiver livre, joga nele.
* **Regra 4 (Estratégia - Cantos):** Se o centro não estiver livre, joga em um dos cantos vagos.

**2. Jogada "Burra" (30% de chance):**
Se a IA "decidir" errar (com base na probabilidade), ela simplesmente escolherá uma célula vazia de forma totalmente aleatória, ignorando qualquer estratégia.

Isso torna o jogo mais divertido e permite que o jogador tenha uma chance real de vencer, em vez de sempre empatar ou perder contra uma IA perfeita.

---

## 🏛️ Arquitetura do Código

O projeto é dividido em duas classes principais:

* `JogoDaVelhaLogica`:
    * Contém toda a lógica de negócio (o "backend").
    * Gerencia o estado do tabuleiro (`self.tabuleiro`).
    * Controla de quem é a vez (`self.jogador_atual`).
    * Verifica as condições de vitória (`_verificar_vencedor`) e empate (`_verificar_empate`).
    * Contém todo o algoritmo de decisão da IA (`_fazer_jogada_ia`).

* `JogoDaVelhaGUI`:
    * Contém toda a lógica da interface gráfica (o "frontend").
    * Cria a janela, os botões (`self.botoes`) e os rótulos de status com `tkinter`.
    * Captura os cliques do jogador (`_on_click_botao`) e os repassa para a classe de lógica.
    * Atualiza a tela (`_atualizar_interface`) com base nas mudanças de estado vindas da lógica.
    * Usa `root.after(500, ...)` para criar um pequeno "delay" artificial, dando a sensação de que a máquina está "pensando".

---

## 🚀 Como Executar

Este é um script Python simples e não requer bibliotecas externas além da `tkinter`, que já vem incluída na instalação padrão do Python.

1.  Certifique-se de ter o **Python 3** instalado em sua máquina.
2.  Salve o código como um arquivo `.py` (ex: `TrabalhoFinal_DCD.py`).
3.  Abra um terminal ou prompt de comando.
4.  Navegue até o diretório onde você salvou o arquivo.
5.  Execute o script com o comando:

    ```bash
    python TrabalhoFinal_DCD.py
    ```
    *(ou `python3 TrabalhoFinal_DCD.py` dependendo da sua configuração)*

6.  A janela do jogo será aberta e você poderá começar a jogar.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3**
* **Tkinter:** Para a biblioteca gráfica padrão.
* **Random:** Para as decisões aleatórias da IA.
