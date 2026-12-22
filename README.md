# Assistente Gamer Multimodal com IA Generativa

Aplicação multimodal (**Visão + Texto**) em **Python** integrada ao modelo **Google Gemini 2.5 Flash**, disponível tanto em interface **Web (Streamlit)** quanto **Desktop nativa (Tkinter)**, para diagnóstico de erros técnicos e suporte contextualizado a *gameplay* a partir de capturas de tela.

---

## 📌 Resumo do Projeto

O **Assistente Gamer Multimodal** permite que o usuário envie um *screenshot* de um jogo (uma mensagem de erro, um *puzzle* visual ou tela de inventário) acompanhado de uma pergunta em linguagem natural. A aplicação processa a imagem via `Pillow`, combina-a com diretrizes de sistema anti-alucinação e retorna instruções objetivas formatadas na interface escolhida.

## 🎯 Problema Resolvido

1. **Barreira de Busca Visual:** Jogadores frequentemente enfrentam erros visuais ou situações de tela difíceis de descrever apenas com palavras-chave em mecanismos de busca tradicionais.
2. **Alucinação de LLMs em Mecânicas de Jogos:** Modelos generativos genéricos tendem a inventar itens, atalhos de teclado inexistentes ou regras de outros jogos quando consultados com temperatura padrão.

Para mitigar esse comportamento, o projeto aplica **engenharia de prompt restritiva** aliada a temperatura reduzida (`temperature = 0.1`), instruindo o modelo a abster-se explicitamente caso não possua certeza factual sobre a mecânica consultada.

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3.10+
- **IA Generativa Multimodal:** Google Generative AI SDK (`google-generativeai` — modelo `gemini-2.5-flash`)
- **Processamento de Imagem:** Pillow (`PIL`)
- **Front-end Web:** Streamlit (`app.py`)
- **Front-end Desktop:** Tkinter com parser customizado de Markdown para `Text` tags (`app_desktop.py`)

## 🏗️ Arquitetura e Decisões Técnicas

```text
assistente-gamer-multimodal/
├── app.py              # Interface Web reativa construída com Streamlit
├── app_desktop.py      # Interface Desktop nativa em Tkinter com renderizador Markdown próprio
├── requirements.txt    # Dependências do projeto
└── .env.example        # Modelo de configuração da variável GEMINI_API_KEY
```

### Decisões Técnicas de Destaque:
- **Dupla Camada de Apresentação:** O mesmo fluxo multimodal foi entregue em duas arquiteturas de UI — uma aplicação web rápida para deploy em nuvem (`Streamlit`) e um cliente desktop leve sem dependência de navegador (`Tkinter`).
- **Renderizador Markdown Nativo no Tkinter:** Como o widget `tk.Text` não interpreta Markdown nativamente, `inserir_texto_formatado()` converte listas (`*` -> `•`) e blocos de destaque (`**negrito**`) dinamicamente em *style tags* tipográficas do Tkinter, melhorando a legibilidade das respostas da IA.
- **Gestão Segura de Credenciais:** Nenhuma chave de API fica *hardcoded* no código. Ambas as interfaces aceitam a variável de ambiente `GEMINI_API_KEY` automaticamente ou permitem inserção mascarada (`type="password"` / `show="*"`) em tempo de execução.

## 📸 Screenshots / Demonstração

> *(Espaço reservado para screenshots das versões Web Streamlit e Desktop Tkinter analisando o print de um jogo)*
> - `[ ] TODO: Adicionar screenshot da interface Web (Streamlit) em execução`
> - `[ ] TODO: Adicionar screenshot da interface Desktop (Tkinter) exibindo resposta formatada`

## 🚀 Como Executar Localmente

### 1. Preparar o Ambiente
```bash
python -m venv .venv

# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# Linux / macOS
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Configurar Chave da API (Opcional)
Obtenha uma chave gratuita no **Google AI Studio** e defina no ambiente (ou informe diretamente na tela do aplicativo):
```powershell
# Windows (PowerShell)
$env:GEMINI_API_KEY="sua_chave_aqui"
```
```bash
# Linux / macOS
export GEMINI_API_KEY="sua_chave_aqui"
```

### 3. Executar a Versão Web (Streamlit)
```bash
streamlit run app.py
```

### 4. Executar a Versão Desktop (Tkinter)
```bash
python app_desktop.py
```

---

## 👤 Autor
Desenvolvido por **João Marcello Galdino Pereira** — Ciência da Computação (UFMT).
