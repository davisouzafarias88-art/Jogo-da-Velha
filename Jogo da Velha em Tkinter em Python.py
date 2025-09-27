import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Jogo da Velha com Placar")
root.resizable(False, False)

jogador_atual = "X"
botoes = []
placar_x = 0
placar_o = 0
tema_escuro = False

label_x = tk.Label(root, text=f"Jogador X: {placar_x}", font=("Arial", 14))
label_x.grid(row=3, column=0, columnspan=3, sticky="w")

label_o = tk.Label(root, text=f"Jogador O: {placar_o}", font=("Arial", 14))
label_o.grid(row=4, column=0, columnspan=3, sticky="w")


def clique_botao(i, j):
    global jogador_atual, placar_x, placar_o
    botao = botoes[i][j]
    if botao["text"] == "":
        botao["text"] = jogador_atual
        if verificar_vitoria(jogador_atual):
            messagebox.showinfo("Vencedor!!", f"O >{jogador_atual}< venceu!")
            if jogador_atual == "X":
                placar_x += 1
                label_x.config(text=f"Jogador X: {placar_x}")
            else:
                placar_o += 1
                label_o.config(text=f"Jogador O: {placar_o}")
            reiniciar_tabuleiro()
        elif verificar_empate():
            messagebox.showinfo("Empate!!", "Ninguém venceu")
            reiniciar_tabuleiro()
        jogador_atual = "O" if jogador_atual == "X" else "X"


def criar_botoes():
    for i in range(3):
        linha = []
        for j in range(3):
            def chamar_botao(x=i, y=j):
                clique_botao(x, y)
            botao = tk.Button(root, text="", width=10, height=5,
                              font=("Arial", 24), command=chamar_botao, bg="#ffffff")
            botao.grid(row=i, column=j)
            linha.append(botao)
        botoes.append(linha)


def verificar_vitoria(jogador):
    for i in range(3):
        if all(botoes[i][j]["text"] == jogador for j in range(3)):
            return True
    for j in range(3):
        if all(botoes[i][j]["text"] == jogador for i in range(3)):
            return True
    if all(botoes[i][i]["text"] == jogador for i in range(3)):
        return True
    if all(botoes[i][2 - i]["text"] == jogador for i in range(3)):
        return True
    return False


def verificar_empate():
    for i in range(3):
        for j in range(3):
            if botoes[i][j]["text"] == "":
                return False
    return True


def reiniciar_tabuleiro():
    for i in range(3):
        for j in range(3):
            botoes[i][j].config(text="")


def zerar_placar():
    global placar_x, placar_o
    placar_x = 0
    placar_o = 0
    label_x.config(text=f"Jogador X: {placar_x}")
    label_o.config(text=f"Jogador O: {placar_o}")


def mostrar_creditos():
    messagebox.showinfo("Créditos", "Jogo da Velha\nDesenvolvido em Python com Tkinter\n👨‍💻 Criado por Você")


def mudar_tema():
    global tema_escuro
    tema_escuro = not tema_escuro
    if tema_escuro:
        root.config(bg="#333333")
        label_x.config(bg="#333333", fg="white")
        label_o.config(bg="#333333", fg="white")
        for linha in botoes:
            for botao in linha:
                botao.config(bg="#555555", fg="white")
        btn_reiniciar.config(bg="#555555", fg="white")
        btn_zerar.config(bg="#555555", fg="white")
        btn_creditos.config(bg="#555555", fg="white")
        btn_tema.config(bg="#555555", fg="white")
    else:
        root.config(bg="#f0f0f0")
        label_x.config(bg="#f0f0f0", fg="black")
        label_o.config(bg="#f0f0f0", fg="black")
        for linha in botoes:
            for botao in linha:
                botao.config(bg="#ffffff", fg="black")
        btn_reiniciar.config(bg="#ffffff", fg="black")
        btn_zerar.config(bg="#ffffff", fg="black")
        btn_creditos.config(bg="#ffffff", fg="black")
        btn_tema.config(bg="#ffffff", fg="black")


criar_botoes()

btn_reiniciar = tk.Button(root, text="Reiniciar Partida", font=("Arial", 12),
                          command=reiniciar_tabuleiro, bg="#ffffff")
btn_reiniciar.grid(row=5, column=0, pady=10)

btn_zerar = tk.Button(root, text="Zerar Placar", font=("Arial", 12),
                      command=zerar_placar, bg="#ffffff")
btn_zerar.grid(row=5, column=1, pady=10)

btn_creditos = tk.Button(root, text="Créditos", font=("Arial", 12),
                         command=mostrar_creditos, bg="#ffffff")
btn_creditos.grid(row=5, column=2, pady=10)

btn_tema = tk.Button(root, text="Mudar Tema", font=("Arial", 12),
                     command=mudar_tema, bg="#ffffff")
btn_tema.grid(row=6, column=0, columnspan=3, pady=10)

root.config(bg="#f0f0f0")
root.mainloop()