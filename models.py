import tkinter as tk

class App:
    def __init__(self, nome):
        self._janela = tk.Tk()
        self._janela.title(nome)
        self._janela.geometry("400x500")
        self._janela.resizable(False, False)
        self.widgets()
        
    def widgets(self):
        # FRAMES
        # FRAME DO TÍTULO
        frame_titulo = tk.Frame(self._janela)
        frame_titulo.place(width=400, height=50)
        
        # FRAME DE OPÇÕES
        frame_opcoes = tk.Frame(self._janela)
        frame_opcoes.place(width=400, height=90, y=50)
        
        # FRAME DE TAREFAS
        frame_tarefas = tk.Frame(self._janela, bg='red')
        frame_tarefas.place(width=400, height=360, y=140)
        
        # WIDGETS
        self.titulo = tk.Label(frame_titulo, text="Gerenciador de Tarefas", font=("Tahoma", 18), bg="#3b3b3b", fg="white")
        self.titulo.place(width=400, height=50, x=0, y=0)
        
        wpwo = 70 # width_padrao_widgets_opces
        hpwo = 70 # height_padrao_widgets_opces
        ypwo = 10 # y_padrao_widgets_opces
        def xpwo(i):
            x = (wpwo * (i - 1)) + (20 * i)
            return x
        
        self.dado1 = tk.Label(frame_opcoes, text="Olá", bg='#3b3b3b', fg="white")
        self.dado1.place(width=wpwo, height=hpwo, x=xpwo(1), y=ypwo)
        
        self.dado2 = tk.Label(frame_opcoes, text="Olá", bg='#3b3b3b', fg="white")
        self.dado2.place(width=wpwo, height=hpwo, x=xpwo(2), y=ypwo)
        
        self.dado3 = tk.Label(frame_opcoes, text="Olá", bg='#3b3b3b', fg="white")
        self.dado3.place(width=wpwo, height=hpwo, x=xpwo(3), y=ypwo)
        
        botao_criar_tarefa = tk.Button(frame_opcoes, text="Criar tarefa", font=("Arial", 12, "bold"), fg="white", bg='#15FF00', command=self.criar_tarefa)
        botao_criar_tarefa.place(width=90, height=50, x=xpwo(4), y=ypwo+10)
        
    def criar_tarefa(self):
        janela_tarefa = tk.Toplevel(self._janela)
        janela_tarefa.geometry("300x300")
        janela_tarefa.mainloop()
        
    def execute(self):
        self._janela.mainloop()