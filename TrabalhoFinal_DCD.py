import tkinter as tk
from tkinter import messagebox
import random

class JogoDaVelhaLogica:

    def __init__(self):
        # 0.7 = 70% de chance de jogar de forma inteligente
        # 0.3 = 30% de chance de fazer uma jogada aleatória
        self.NIVEL_DIFICULDADE = 0.7
        self.resetar_jogo()

    def resetar_jogo(self):
        self.tabuleiro = [[" " for _ in range(3)] for _ in range(3)]
        self.jogador_atual = "X"  # Humano sempre começa
        self.vencedor = None
        self.jogo_terminou = False

    def _verificar_vencedor(self):
        # Linhas
        for i in range(3):
            if self.tabuleiro[i][0] == self.tabuleiro[i][1] == self.tabuleiro[i][2] != " ":
                return True
        # Colunas
        for i in range(3):
            if self.tabuleiro[0][i] == self.tabuleiro[1][i] == self.tabuleiro[2][i] != " ":
                return True
        # Diagonais
        if self.tabuleiro[0][0] == self.tabuleiro[1][1] == self.tabuleiro[2][2] != " ":
            return True
        if self.tabuleiro[0][2] == self.tabuleiro[1][1] == self.tabuleiro[2][0] != " ":
            return True
        return False

    def _verificar_empate(self):
        if not self.vencedor:
            for linha in self.tabuleiro:
                if " " in linha:
                    return False
            return True
        return False

    def _fazer_jogada_no_tabuleiro(self, linha, coluna):
        self.tabuleiro[linha][coluna] = self.jogador_atual

        if self._verificar_vencedor():
            self.vencedor = self.jogador_atual
            self.jogo_terminou = True
        elif self._verificar_empate():
            self.vencedor = "Empate"
            self.jogo_terminou = True
        else:
            self.jogador_atual = "O" if self.jogador_atual == "X" else "X"

    def processar_jogada_humano(self, linha, coluna):
        if not self.jogo_terminou and self.jogador_atual == "X" and self.tabuleiro[linha][coluna] == " ":
            self._fazer_jogada_no_tabuleiro(linha, coluna)
        else:
            return False

        if not self.jogo_terminou and self.jogador_atual == "O":
            self.root.after(500, self._fazer_jogada_ia)

        return True

    def _fazer_jogada_ia(self):
        # Decide se vai jogar de forma inteligente ou burra
        if random.random() < self.NIVEL_DIFICULDADE:
            # Regra 1: Tenta vencer
            jogada = self._encontrar_jogada_vencedora_ou_bloqueio("O")
            if jogada:
                self._fazer_jogada_no_tabuleiro(jogada[0], jogada[1])
                self.gui.atualizar_interface_apos_ia()  # Notifica a GUI
                return

            # Regra 2: Tenta bloquear
            jogada = self._encontrar_jogada_vencedora_ou_bloqueio("X")
            if jogada:
                self._fazer_jogada_no_tabuleiro(jogada[0], jogada[1])
                self.gui.atualizar_interface_apos_ia()  # Notifica a GUI
                return

            # Regra 3: Estratégia (centro)
            if self.tabuleiro[1][1] == " ":
                self._fazer_jogada_no_tabuleiro(1, 1)
                self.gui.atualizar_interface_apos_ia()  # Notifica a GUI
                return

            # Regra 4: Estratégia (cantos)
            cantos = [(0, 0), (0, 2), (2, 0), (2, 2)]
            random.shuffle(cantos)
            for canto in cantos:
                if self.tabuleiro[canto[0]][canto[1]] == " ":
                    self._fazer_jogada_no_tabuleiro(canto[0], canto[1])
                    self.gui.atualizar_interface_apos_ia()  # Notifica a GUI
                    return
        # Joga em qualquer lugar vago
        vazios = []
        for i in range(3):
            for j in range(3):
                if self.tabuleiro[i][j] == " ":
                    vazios.append((i, j))

        if vazios:
            jogada_aleatoria = random.choice(vazios)
            self._fazer_jogada_no_tabuleiro(jogada_aleatoria[0], jogada_aleatoria[1])
            self.gui.atualizar_interface_apos_ia()  # Notifica a GUI

    def _encontrar_jogada_vencedora_ou_bloqueio(self, simbolo):
        for i in range(3):
            for j in range(3):
                if self.tabuleiro[i][j] == " ":
                    self.tabuleiro[i][j] = simbolo
                    if self._verificar_vencedor():
                        self.tabuleiro[i][j] = " "
                        return (i, j)
                    self.tabuleiro[i][j] = " "
        return None

class JogoDaVelhaGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Jogo da Velha (Solo - Fácil)")
        self.root.minsize(300, 400)

        self.logica = JogoDaVelhaLogica()
        self.logica.gui = self
        self.logica.root = root

        self.botoes = [[None for _ in range(3)] for _ in range(3)]
        self._criar_widgets()

    def _criar_widgets(self):
        frame_tabuleiro = tk.Frame(self.root)
        frame_tabuleiro.pack(pady=20, padx=20, expand=True, fill=tk.BOTH)

        for i in range(3):
            frame_tabuleiro.grid_rowconfigure(i, weight=1)
            frame_tabuleiro.grid_columnconfigure(i, weight=1)

        for i in range(3):
            for j in range(3):
                self.botoes[i][j] = tk.Button(
                    frame_tabuleiro,
                    text=" ",
                    font=('Arial', 40, 'bold'),
                    width=5,
                    height=2,
                    command=lambda linha=i, col=j: self._on_click_botao(linha, col)
                )
                self.botoes[i][j].grid(row=i, column=j, sticky="nsew")

        self.label_status = tk.Label(self.root, text="Sua vez (X)", font=('Arial', 16))
        self.label_status.pack(pady=(0, 10))

        btn_reiniciar = tk.Button(self.root, text="Reiniciar Jogo", font=('Arial', 12), command=self._reiniciar_jogo)
        btn_reiniciar.pack(pady=10, fill=tk.X, padx=20)

    def _on_click_botao(self, linha, col):
        # Desabilita botões enquanto o humano e a IA jogam
        self._travar_tabuleiro()

        jogada_valida = self.logica.processar_jogada_humano(linha, col)

        if jogada_valida:
            # Atualiza a jogada do HUMANO imediatamente
            self._atualizar_interface()

            if self.logica.jogo_terminou:
                self._anunciar_fim_de_jogo()
                self._destravar_tabuleiro()  # Fim de jogo, pode destravar (ou não, mas reiniciar resolve)
        else:
            # Jogada inválida (clicou em célula ocupada), destrava
            self._destravar_tabuleiro()

    def atualizar_interface_apos_ia(self):
        #Atualiza a GUI após a IA ter feito sua jogada.
        self._atualizar_interface()
        if self.logica.jogo_terminou:
            self._anunciar_fim_de_jogo()

        # Destrava o tabuleiro para a próxima jogada do humano
        if not self.logica.jogo_terminou:
            self._destravar_tabuleiro()

    def _travar_tabuleiro(self):
        #Impede o jogador de clicar enquanto a IA 'pensa'.
        for i in range(3):
            for j in range(3):
                self.botoes[i][j].config(state=tk.DISABLED)

    def _destravar_tabuleiro(self):
    #Libera os cliques (apenas em botões vazios).
        for i in range(3):
            for j in range(3):
                if self.logica.tabuleiro[i][j] == " ":
                    self.botoes[i][j].config(state=tk.NORMAL)

    def _atualizar_interface(self):
        #Sincroniza a GUI com o estado da classe de lógica.
        for i in range(3):
            for j in range(3):
                texto_botao = self.logica.tabuleiro[i][j]
                self.botoes[i][j].config(text=texto_botao)
                if texto_botao == "X":
                    self.botoes[i][j].config(fg="blue")
                elif texto_botao == "O":
                    self.botoes[i][j].config(fg="red")

        if not self.logica.jogo_terminou:
            if self.logica.jogador_atual == "X":
                self.label_status.config(text="Sua vez (X)")
            else:
                self.label_status.config(text="Máquina está 'pensando'...")
        else:
            if self.logica.vencedor == "Empate":
                self.label_status.config(text="O jogo empatou!")
            elif self.logica.vencedor == "X":
                self.label_status.config(text="Parabéns, você venceu!")
            else:
                self.label_status.config(text="A máquina venceu!")

    def _anunciar_fim_de_jogo(self):
        if self.logica.vencedor == "Empate":
            messagebox.showinfo("Fim de Jogo", "Deu velha! O jogo empatou.")
        elif self.logica.vencedor == "X":
            messagebox.showinfo("Fim de Jogo", "Parabéns! Você venceu a máquina!")
        else:
            messagebox.showinfo("Fim de Jogo", "Que pena! A máquina venceu.")

        # Desabilita todos os botões (mesmo os já desabilitados)
        self._travar_tabuleiro()

    def _reiniciar_jogo(self):
        self.logica.resetar_jogo()
        self._destravar_tabuleiro()  # Libera todos os botões
        for i in range(3):
            for j in range(3):
                self.botoes[i][j].config(text=" ", fg="black")
        self._atualizar_interface()



def main():
    root = tk.Tk()
    app = JogoDaVelhaGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()