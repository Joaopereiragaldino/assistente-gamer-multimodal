import os
import streamlit as st
import google.generativeai as genai
from PIL import Image

# --- CONFIGURAÇÃO DA PÁGINA ---
st.set_page_config(page_title="Wiki de Jogos IA", page_icon="🎮", layout="centered")

# --- BARRA LATERAL (SIDEBAR) PARA A CHAVE DA API ---
with st.sidebar:
    st.header("⚙️ Configuração")
    st.write("Para testar o protótipo, insira sua chave do Google AI Studio.")
    api_key_input = st.text_input("Chave da API (Gemini):", type="password", placeholder="Ou defina GEMINI_API_KEY no ambiente")
    api_key = api_key_input or os.getenv("GEMINI_API_KEY", "")
    st.markdown("---")
    st.write("ℹ️ **Sobre este projeto:** Protótipo de Deep Learning que utiliza LLM Multimodal para suporte em jogos.")

# --- TÍTULO E CABEÇALHO ---
st.title("🎮 Assistente Gamer Multimodal")
st.write("""
Faça o upload de um print do seu jogo (uma tela de erro, uma fase difícil, um item misterioso) 
e faça sua pergunta. A IA vai analisar a imagem e te dar a solução!
""")

# --- UPLOAD DE IMAGEM E PERGUNTA (FRONT-END) ---
imagem_upload = st.file_uploader("1️⃣ Envie o print da tela do jogo (JPG ou PNG)", type=["jpg", "jpeg", "png"])
pergunta_usuario = st.text_input("2️⃣ Qual é a sua dúvida?", placeholder="Ex: Como resolvo esse erro 'chaosbeach' ao abrir o jogo?")

# --- BOTÃO DE AÇÃO E LÓGICA (BACK-END) ---
if st.button("Buscar Solução na Wiki 🚀"):
    
    # Validações de segurança (agora a imagem não é mais obrigatória)
    if not api_key:
        st.warning("⚠️ Por favor, insira sua chave da API na barra lateral para continuar.")
    elif not pergunta_usuario:
        st.warning("⚠️ Por favor, digite sua dúvida.")
    else:
        # Tudo certo! Vamos processar
        try:
            with st.spinner('Consultando a base de dados da IA...'):
                genai.configure(api_key=api_key)
                
                # 1. CORREÇÃO DO 404: Usando o modelo correto e disponível
                modelo = genai.GenerativeModel('models/gemini-2.5-flash')
                
                # 2. TÉCNICA ANTI-ALUCINAÇÃO (Prompt Restritivo)
                prompt_sistema = """
                Você é um especialista altamente preciso em detonados de jogos. 
                Sua tarefa é ajudar o usuário com dúvidas reais de gameplay ou erros técnicos.
                
                REGRAS OBRIGATÓRIAS:
                - Baseie-se APENAS nas mecânicas e lógicas reais que existem no jogo.
                - NUNCA invente itens, regras ou soluções que não pertencem ao jogo original.
                - Se você não tiver certeza absoluta da resposta ou não conhecer o puzzle, diga exatamente isto: 'Infelizmente, não tenho dados precisos sobre esse puzzle na minha base de conhecimento no momento.' Não tente adivinhar.
                """
                
                if imagem_upload:
                    imagem_pil = Image.open(imagem_upload)
                    conteudo = [prompt_sistema, imagem_pil, pergunta_usuario]
                else:
                    conteudo = [prompt_sistema, pergunta_usuario]
                
                # 3. TÉCNICA ANTI-ALUCINAÇÃO (Temperatura próxima a zero)
                resposta = modelo.generate_content(
                    conteudo,
                    generation_config={"temperature": 0.1} # Deixa a IA focada apenas em fatos concretos
                )
                
                st.success("✅ Solução Encontrada!")
                st.write(resposta.text)
                    
        except Exception as e:
            st.error(f"❌ Erro: {e}")