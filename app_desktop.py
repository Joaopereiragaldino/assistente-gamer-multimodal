import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image                        # Pillow: para abrir e manipular imagens
import google.generativeai as genai          #  Para usar o Gemini

# Armazena o caminho da imagem escolhida pelo usuário.
caminho_imagem_selecionada = None

# BACK-END — LÓGICA E EVENTOS

def selecionar_imagem():
    """
    Abre o explorador de arquivos do sistema para o usuário
    escolher um print do jogo. Aceita apenas .jpg, .jpeg e .png.
    Atualiza o label na tela para confirmar o arquivo carregado.
    """
    global caminho_imagem_selecionada

    # Abre a janela nativa do sistema operacional para seleção de arquivo
    caminho = filedialog.askopenfilename(
        title="Selecione o print do jogo",
        filetypes=[("Imagens", "*.jpg *.jpeg *.png")]  # Só mostra imagens
    )

    # Só atualiza se o usuário realmente escolheu um arquivo (não cancelou)
    if caminho:
        caminho_imagem_selecionada = caminho

        lbl_imagem_status.config(
            text=f"✅ Imagem carregada: {caminho.split('/')[-1]}",
            fg="green"
        )


def inserir_texto_formatado(widget_texto, texto_markdown):
    """
    Converte o texto em formato Markdown retornado pela IA
    em formatação visual real dentro do widget de texto do Tkinter.

    O Tkinter não entende Markdown nativamente, então essa função:
    - Substitui "* item" por "• item" (marcadores de lista)
    - Aplica negrito em tudo que estiver entre ** **
    """

    # Limpa qualquer conteúdo anterior na caixa de resposta
    widget_texto.delete("1.0", tk.END)

    # Define as "tags" de estilo que serão usadas para formatar o texto
    widget_texto.tag_configure("negrito", font=("Arial", 10, "bold"))
    widget_texto.tag_configure("normal",  font=("Arial", 10))

    # Substitui o marcador de lista do Markdown (*) pelo símbolo visual (•)
    texto_limpo = texto_markdown.replace("* ", "• ")

    # Divide o texto em partes usando "**" como separador
    partes = texto_limpo.split("**")

    # Percorre as partes: índices pares = texto normal | índices ímpares = negrito
    # Porque o Markdown coloca texto entre dois "**"
    for i, parte in enumerate(partes):
        if i % 2 != 0:  # Índice ímpar: estava entre ** **
            widget_texto.insert(tk.END, parte, "negrito")
        else:            # Índice par: texto comum
            widget_texto.insert(tk.END, parte, "normal")


def buscar_solucao():
    """
    Função principal. É chamada quando o usuário clica em 'Buscar Solução'.

    Fluxo:
    1. Valida os campos obrigatórios (API key e pergunta)
    2. Configura e chama o modelo Gemini do Google
    3. Envia a pergunta (e a imagem, se houver) para a IA
    4. Exibe a resposta formatada na caixa de texto
    """

    # Lê o valor atual dos campos de entrada da interface (com fallback para variável de ambiente)
    api_key = entry_api.get().strip() or os.getenv("GEMINI_API_KEY", "")
    pergunta = text_pergunta.get("1.0", tk.END).strip()  

    # Validações básicas antes de chamar a API 
    if not api_key:
        messagebox.showwarning("Aviso", "⚠️ Por favor, insira sua chave da API.")
        return
    if not pergunta:
        messagebox.showwarning("Aviso", "⚠️ Por favor, digite sua dúvida.")
        return

    # Desabilita o botão enquanto processa, evitando cliques duplicados
    btn_buscar.config(text="Analisando... Aguarde ⏳", state=tk.DISABLED)
    janela.update()  

    try:
        # Configura a biblioteca do Google com a chave da API fornecida
        genai.configure(api_key=api_key)

        # Inicializa o modelo Gemini 2.5 Flash 
        modelo = genai.GenerativeModel('models/gemini-2.5-flash')

        # Prompt de sistema
        # Instruções claras para reduzir alucinações e respostas incorretas
        prompt_sistema = """
        Você é um especialista altamente preciso em detonados de jogos. 
        Sua tarefa é ajudar o usuário com dúvidas reais de gameplay ou erros técnicos.
        
        REGRAS OBRIGATÓRIAS:
        - Baseie-se APENAS nas mecânicas e lógicas reais que existem no jogo.
        - NUNCA invente itens, regras ou soluções que não pertencem ao jogo original.
        - NUNCA mencione teclas de atalho padrão do teclado ou controle (como Q, E, C, X, L1, R2). Refira-se às ações e habilidades APENAS pelo nome delas.
        - Se não tiver certeza, diga: 'Não tenho dados precisos sobre esse assunto no momento.'
        """

        # Monta o conteúdo enviado para a IA
        if caminho_imagem_selecionada:
            imagem_pil = Image.open(caminho_imagem_selecionada)  # Carrega a imagem com Pillow
            conteudo = [prompt_sistema, imagem_pil, pergunta]    # IA recebe: regras + imagem + texto
        else:
            conteudo = [prompt_sistema, pergunta]                # IA recebe: regras + texto apenas

        # Isso é importante para evitar que a IA "invente" informações sobre o jogo
        resposta = modelo.generate_content(
            conteudo,
            generation_config={"temperature": 0.1}
        )

        # Exibe a resposta na interface, com formatação de negrito e listas
        inserir_texto_formatado(text_resposta, resposta.text)

    except Exception as e:
        # Captura qualquer erro (API key inválida, sem internet, etc.) e avisa o usuário
        messagebox.showerror("Erro", f"❌ Ocorreu um erro: {e}")

    finally:
        # Bloco "finally" sempre executa, com erro ou sem erro
        # Reativa o botão para que o usuário possa fazer novas perguntas
        btn_buscar.config(text="Buscar Solução na Wiki 🚀", state=tk.NORMAL)


# FRONT-END — CONSTRUÇÃO DA INTERFACE GRÁFICA COM TKINTER

# Cria a janela principal da aplicação
janela = tk.Tk()
janela.title("🎮 Wiki de Jogos IA - Versão Desktop")
janela.geometry("650x700")       # Define o tamanho inicial
janela.configure(padx=20, pady=20) 

# Título da janela
tk.Label(janela, text="Assistente Gamer Multimodal", font=("Arial", 16, "bold")).pack(pady=(0, 10))

# Campo para inserir a chave da API 
tk.Label(janela, text="⚙️ Chave da API (Gemini):", font=("Arial", 10, "bold")).pack(anchor="w")
entry_api = tk.Entry(janela, show="*", width=60)  # oculta os caracteres da chave API (como senha)
if os.getenv("GEMINI_API_KEY"):
    entry_api.insert(0, os.getenv("GEMINI_API_KEY", ""))
entry_api.pack(pady=5, anchor="w")

# Seção de upload de imagem 
tk.Label(janela, text="1️⃣ Envie o print da tela do jogo (Opcional):", font=("Arial", 10, "bold")).pack(anchor="w", pady=(15, 0))
btn_imagem = tk.Button(janela, text="📂 Escolher Imagem", command=selecionar_imagem)  # Chama a função ao clicar
btn_imagem.pack(pady=5, anchor="w")


lbl_imagem_status = tk.Label(janela, text="Nenhuma imagem selecionada", fg="gray")
lbl_imagem_status.pack(anchor="w")

# Campo de texto para a pergunta do usuário 
tk.Label(janela, text="2️⃣ Qual é a sua dúvida?", font=("Arial", 10, "bold")).pack(anchor="w", pady=(15, 0))
text_pergunta = tk.Text(janela, height=3, width=75) 
text_pergunta.pack(pady=5)

# Botão principal de ação 
btn_buscar = tk.Button(
    janela,
    text="Buscar Solução na Wiki 🚀",
    command=buscar_solucao,   # Função chamada ao clicar
    bg="#4CAF50",             
    fg="white",               
    font=("Arial", 11, "bold"),
    padx=10, pady=5
)
btn_buscar.pack(pady=20)

# Caixa de exibição da resposta da IA 
tk.Label(janela, text="Resposta da IA:", font=("Arial", 10, "bold")).pack(anchor="w")
text_resposta = tk.Text(
    janela,
    height=15,      
    width=75,
    wrap=tk.WORD,    # Quebra de linha por palavra 
    bg="#f4f4f4"     # Cor cinza
)
text_resposta.pack(pady=5)

# Loop principal da aplicação 
janela.mainloop()