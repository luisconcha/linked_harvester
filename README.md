![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/github/license/luisconcha/linked_harvester)
![Status](https://img.shields.io/badge/status-Em%20Desenvolvimento-yellow)


# 🔗 LinkedHarvester

Projeto para extração automatizada de URLs do LinkedIn a partir de conversas exportadas do WhatsApp em `.txt`. O objetivo é facilitar a coleta e o acompanhamento de novos contatos compartilhados em grupos — especialmente no contexto de networking profissional.

> 📌 Este script é útil para quem participa de grupos ativos no WhatsApp (como MBA, eventos ou comunidades técnicas) e deseja manter um controle inteligente das URLs de perfis recebidos.

---

## 📁 Estrutura de Pastas

```
linked_harvester/
├── data/
│   ├── .gitkeep
│   ├── linkedin_output_urls.txt       ← Histórico de todas as URLs
│   ├── linkedin_new_urls.txt          ← Novas URLs encontradas
│   └── Conversa do WhatsApp....txt    ← (Arquivo exportado do celular - manual)
├── extract_urls.py.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Pré-requisitos

- Python 3.8+
- Git instalado
- Exportar manualmente o arquivo `.txt` da conversa do WhatsApp usando seu **celular**
  > _Obs: o WhatsApp Web não permite exportar conversas. Use a opção "Exportar conversa" no app móvel._

---

## 📦 Como rodar o projeto

### 1. Clone o repositório

```bash
git clone git@github.com:luisconcha/linked_harvester.git
cd linked_harvester
```

### 2. Crie o ambiente virtual (recomendado)

```bash
python3 -m venv .venv
```

### 3. Ative o ambiente virtual

- **Linux/macOS:**

```bash
source .venv/bin/activate
```

- **Windows:**

```cmd
.venv\Scripts\activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Coloque o arquivo exportado do WhatsApp em `data/`

> Exemplo de nome: `Conversa do WhatsApp com MBA  T02  Bate-papo e Networking.txt`  
> O script detecta automaticamente o arquivo `.txt` que **não seja** de saída (ou seja, diferente dos arquivos controlados).

---

## ▶️ Executar o script

```bash
python extract_urls.py
```

O terminal mostrará:

- Total de novas URLs encontradas
- Caminhos salvos
- Atualização do histórico

---

## 🚀 Futuro

- Integração com **Playwright** para automatizar:
  - Baixar as Urls novas do chat do grupo via WhatsApp web
  - Abertura de perfis e envio de mensagens para o novos contatos do LinkedIn

---

## 🧠 Dica

Você pode rodar este script periodicamente sempre que tiver um novo arquivo `.txt` da conversa!

---

## 👨‍💻Autor

Script desenvolvido por Luis Alberto Concha Curay.
