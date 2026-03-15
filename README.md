# 🤖 Discord Bot: Music & AI Integration

Este projeto consiste em um bot para Discord multifuncional, capaz de integrar inteligência artificial (OpenAI GPT) para conversação e um sistema avançado de streaming de áudio (YouTube) com gerenciamento de filas. Desenvolvido como parte dos meus estudos em Ciência da Computação no IFMA.

## 🚀 Funcionalidades

-   **🧠 IA Integrada:** Respostas inteligentes via API da OpenAI (`gpt-3.5-turbo`).
-   **🎵 Player de Música:** Busca direta no YouTube por nome ou URL.
-   **📂 Sistema de Fila (Queue):** Adiciona múltiplas músicas e as reproduz sequencialmente.
-   **⏩ Comandos de Controle:** Pular músicas (`!proximo`) e parar a reprodução (`!stop`).
-   **🛡️ Segurança:** Gerenciamento de tokens via variáveis de ambiente (`.env`).
-   **⚡ Estabilidade:** Protocolo de voz atualizado (Dave 2026) e reconexão automática via FFmpeg.

## 🛠️ Tecnologias Utilizadas

-   **Linguagem:** Python 3.14+
-   **Biblioteca Principal:** [Discord.py](https://github.com/Rapptz/discord.py)
-   **IA:** [OpenAI SDK](https://github.com/openai/openai-python)
-   **Extração de Mídia:** [yt-dlp](https://github.com/yt-dlp/yt-dlp)
-   **Processamento de Áudio:** FFmpeg
-   **Ambiente:** Python Virtual Environment (venv) e Chocolatey (gerenciador de pacotes).

## 📋 Pré-requisitos

Antes de rodar o bot, você precisará instalar:

1.  **FFmpeg:** Essencial para o processamento de áudio.
    ```bash
    choco install ffmpeg
    ```
2.  **Node.js:** Necessário para o `yt-dlp` processar JavaScript do YouTube.
    ```bash
    choco install nodejs
    ```

## 🔧 Configuração e Instalação

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/seu-usuario/seu-repositorio.git](https://github.com/seu-usuario/seu-repositorio.git)
    cd "Bot Discord"
    ```

2.  **Crie e ative o Ambiente Virtual:**
    ```powershell
    python -m venv venv
    .\venv\Scripts\Activate.ps1
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure as Variáveis de Ambiente:**
    Crie um arquivo `.env` na raiz do projeto:
    ```env
    DISCORD_TOKEN=seu_token_aqui
    OPENAI_KEY=sua_chave_api_aqui
    ```

## 🎮 Como Usar

Com o bot online, utilize os seguintes comandos no Discord:

| Comando | Descrição |
| :--- | :--- |
| `!gpt [pergunta]` | Envia uma pergunta para a Inteligência Artificial. |
| `!play [nome/url]` | Busca e toca uma música (ou adiciona à fila). |
| `!proximo` | Pula para a próxima música da fila. |
| `!stop` | Para a música e desconecta o bot do canal de voz. |

## 🛡️ Segurança e Boas Práticas (Cybersecurity)

Este projeto implementa:
-   **Data Masking:** Chaves de API nunca são expostas no código fonte.
-   **Princípio do Menor Privilégio:** O bot utiliza apenas os Intents necessários (`message_content` e `voice_states`).
-   **Error Handling:** Tratamento de exceções para evitar vazamento de logs do sistema.

---
Desenvolvido por **Gabriel Viana da Costa** 🎓