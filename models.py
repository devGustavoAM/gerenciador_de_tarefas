import tkinter as tk
from tkinter import ttk
from tkcalendar import Calendar, DateEntry

class App:
    categorias = []
    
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
        janela_tarefa.geometry("300x300+400+200")
        janela_tarefa.resizable(False, False)
        
        def tarefa_armazenada():
            titulo = entry_titulo.get()
            descricao = entry_descricao.get("1.0", "end-1c")
            data_alvo = entry_data.get()
            categoria = select_categoria.get()
            importancia = select_importancia.get()
            
            tarefa = {
                'titulo': titulo, 
                'descricao': descricao,
                'data_alvo': data_alvo,
                'categoria': categoria,
                'importancia': importancia
            }
            
            return tarefa
        
        def cancelar_tarefa():
            janela_tarefa.destroy()
        
        def btn_criar_tarefa():
            t = tarefa_armazenada()
            tarefa = Tarefa(t['titulo'], t['descricao'], t['data_alvo'], t['categoria'], t['importancia'])
            janela_tarefa.destroy()
            
        def btn_criar_tarefa_e_novo():
            t = tarefa_armazenada()
            tarefa = Tarefa(t['titulo'], t['descricao'], t['data_alvo'], t['categoria'], t['importancia'])
            janela_tarefa.destroy()
            App.criar_tarefa(self)
        
        entry_titulo = tk.Entry(janela_tarefa, font=20)
        entry_titulo.place(width=280, height=25, x=10, y=10)
        
        entry_descricao = tk.Text(janela_tarefa, height=5, width=40, wrap=tk.WORD)
        entry_descricao.place(width=280, x=10, y=45)
        
        entry_data = DateEntry(janela_tarefa, width=280, height=25)
        entry_data.place(width=280, x=10, y=140)
        
        select_categoria = ttk.Combobox(janela_tarefa, values=["Opção 1", "Opção 2","Opção 3"])
        select_categoria.set("Selecione a categoria")
        select_categoria.place(height=25, width=150, x=10, y=170)
        
        select_importancia = ttk.Combobox(janela_tarefa, values=["Alta", "Média","Baixa"])
        select_importancia.set("Selecione a importancia")
        select_importancia.place(height=25, width=150, x=10, y=200)
        
        btn_cancelar = tk.Button(janela_tarefa, text="Cancelar", command=cancelar_tarefa)
        btn_cancelar.place(width=80, height=40, x=10, y=250)
        
        btn_criar_task = tk.Button(janela_tarefa, text="Criar", command=btn_criar_tarefa)
        btn_criar_task.place(width=80, height=40, x=110, y=250)
        
        btn_criar_e_novo = tk.Button(janela_tarefa, text="Criar e Novo", command=btn_criar_tarefa_e_novo)
        btn_criar_e_novo.place(width=80, height=40, x=210, y=250)
        
        janela_tarefa.mainloop()
        
        lista = ['*Título', '*descrição', 'data de criação -> criada quando salvar a tarefa', 'data alvo', 'categoria', 'importância']  
        
    def execute(self):
        self._janela.mainloop()
        
class Tarefa(App):
    def __init__(self, titulo, descricao, data_alvo=None, categoria=None, importancia=None):
        self._titulo = titulo
        self._descricao = descricao
        self._data_alvo = data_alvo
        self.categoria = categoria
        self.importancia = importancia
        
    def mostrar_tarefa(self):
        self.criar_tarefa()