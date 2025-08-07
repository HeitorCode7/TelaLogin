import customtkinter as ctk

#Aparencia 
ctk.set_appearance_mode('dark')

def validar_login():
    usuario = campo_user.get()
    senha_user = campo_senha.get()

    if usuario.strip() == "" or senha_user.strip() == "":
        mensagem_erro.configure(text="Usuário e senha devem ser preenchidos.")
    else:
        mensagem_erro.configure(text="Login bem-sucedido!", text_color="green")
        print(f"Usuário: {usuario}, Senha: {senha_user}")


#Criar Janela
app = ctk.CTk()
app.title('Sistema de Login')
app.geometry('400x400')

#Label
user = ctk.CTkLabel(app,text = 'Usuário')
user.pack(pady=10)

mensagem_erro = ctk.CTkLabel(app, text="", text_color="red")
mensagem_erro.pack(pady=5)

#Entry
campo_user = ctk.CTkEntry(app,placeholder_text = 'Digite seu usuário' )
campo_user.pack(pady=10)

#Label
senha = ctk.CTkLabel(app,text = 'Senha')
senha.pack(pady=10)

#Entry
campo_senha = ctk.CTkEntry(app,placeholder_text = 'Digite sua senha', show='*' )
campo_senha.pack(pady=10)

#Label
mensagem_erro = ctk.CTkLabel(app, text="", text_color="red")
mensagem_erro.pack(pady=5)



#Botao
botao = ctk.CTkButton(app,text='Login', command=validar_login)
botao.pack(pady=10)


#Inicialização
app.mainloop()