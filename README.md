<p align="center">
  <img src="assets/heavyscan-logo.png" width="380" alt="HeavyScan Official Logo" />
</p>

<h1 align="center">AI FDE em 20 Páginas — Edição PT-BR (HeavyScan)</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-0D1117?style=for-the-badge&logo=python&logoColor=39D353" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/ReportLab-PDF_Vetorial-0D1117?style=for-the-badge&logo=adobeacrobatreader&logoColor=EE5E1A" alt="ReportLab PDF Vetorial" />
  <img src="https://img.shields.io/badge/AI_FDE-20_Páginas_PT--BR-0D1117?style=for-the-badge&logo=gitbook&logoColor=38BDF8" alt="AI FDE 20 Páginas PT-BR" />
  <img src="https://img.shields.io/badge/HeavyScan-Edition-0D1117?style=for-the-badge&logo=shield&logoColor=39D353" alt="HeavyScan Edition" />
  <img src="https://img.shields.io/badge/Licença-MIT-0D1117?style=for-the-badge&logo=opensourceinitiative&logoColor=FFFFFF" alt="Licença MIT" />
</p>

Guia técnico completo **AI FDE (Forward-Deployed Engineer de IA) em 20 Páginas**, integralmente traduzido para **Português (PT-BR)**, diagramado em alta precisão vetorial com todos os 20 fluxogramas arquiteturais reconstruídos em código e identidade visual **HeavyScan**.

📄 **Download direto do PDF pronto:** [`AI-FDE-em-20-Paginas-PTBR.pdf`](./AI-FDE-em-20-Paginas-PTBR.pdf)

---

## 🖼️ Demonstração Visual (Exemplos)

### Parte 1 — Roteiro de Três Semanas & O Papel de FDE (Páginas 01 e 02)
![Fundamentos e Papel de FDE](docs/images/01_fundamentos_e_papel_fde.png)

### Parte 2 — Arquitetura de Agentes & Engenharia de Harness (Páginas 06 e 09)
![Agentes e Engenharia de Harness](docs/images/02_agentes_e_engenharia_harness.png)

### Parte 3 — RAG, Protocolo MCP & Fluxos Duráveis com LangGraph (Páginas 12 e 14)
![RAG, MCP e Fluxos Duráveis LangGraph](docs/images/03_rag_mcp_e_langgraph.png)

### Parte 4 — Segurança de Agentes, Políticas & UnderCover Copilot (Páginas 17 e 20)
![Segurança de Agentes e UnderCover Copilot](docs/images/04_seguranca_e_undercover_copilot.png)

---

## 🚀 Principais Recursos / Módulos

- **Tradução Técnica Integral (20 Páginas / 100 Seções / 300 Tópicos):** Adaptação fiel para o português brasileiro técnico preservando conceitos essenciais de engenharia de IA aplicada (`AI FDE`, `Harness`, `ADLC`, `KV cache`, `MoE`, `MCP`, `RAG`, `Langfuse`, `Qdrant`, `LangGraph`, `Cedar`, `AgentCore`).
- **20 Diagramas Vetoriais Nativos (`src/diagrams.py`):** Todos os fluxogramas de controle de agentes, matrizes de avaliação, topologias MCP/RAG, checkpoints duráveis em Postgres e barreiras de segurança renderizados diretamente em primitivas vetoriais nítidas (texto 100% selecionável e pesquisável).
- **Identidade Visual Oficial HeavyScan:** Inserção da logo oficial padrão **HeavyScan** ([`assets/heavyscan-logo.png`](./assets/heavyscan-logo.png) e [`assets/heavyscan-logo-badge.png`](./assets/heavyscan-logo-badge.png)) em alta definição no cabeçalho e no rodapé editorial de todas as 20 páginas.
- **Sumário Completo das 4 Partes do Guia:**
  - **Parte 1 — Fundamentos & Roteiro (Págs. 01–02):** Roteiro prático de 3 semanas e atribuições técnicas/humanas do Forward-Deployed Engineer.
  - **Parte 2 — Semana 1: Construção (Págs. 03–09):** Primeiro loop de agente, orçamento de tokens e custos de LLMs, fronteira de Pareto e METR, separação Modelo vs. Harness, agentes de codificação (`AGENTS.md` / `CLAUDE.md`), inferência local (`Ollama` / `vLLM`) e engenharia de harness.
  - **Parte 3 — Semana 2: Medir & Escalar (Págs. 10–15):** Avaliações rigorosas (matriz de confusão, precisão, recall, Kappa de Cohen), observabilidade com `Langfuse`, `RAG` + `MCP`, memória de curto/longo prazo com `Qdrant`, fluxos duráveis com `LangGraph` (`interrupt()` / `Supabase Postgres`) e enxames com melhoria controlada.
  - **Parte 4 — Semana 3: Implantar & Liderar (Págs. 16–20):** Liderança do ciclo ADLC de 5 fases junto ao cliente, segurança de agentes e mitigação da tríade letal/prompt injection, governança com `AgentCore Gateway` + políticas `Cedar` + `IAM`, deploy em produção no `AgentCore Runtime` e entrega operacional do `UnderCover Copilot`.

---

## 🏗️ Arquitetura do Projeto

```text
ai-fde-20-paginas-ptbr/
├── AI-FDE-em-20-Paginas-PTBR.pdf      # PDF final traduzido (20 páginas vetoriais com logo HeavyScan)
├── generate_pdf.py                    # CLI principal de compilação vetorial (ReportLab + fontes UTF-8)
├── requirements.txt                   # Dependências Python enxutas (reportlab>=4.0.0)
├── assets/
│   ├── heavyscan-logo.png             # Logo oficial padrão HeavyScan (arte completa em alta resolução)
│   └── heavyscan-logo-badge.png       # Emblema oficial HeavyScan enquadrado para cabeçalho e rodapé do PDF
├── src/
│   ├── __init__.py                    # Inicialização do pacote gerador
│   ├── pages_data.py                  # Base estruturada das 20 páginas traduzidas em PT-BR
│   └── diagrams.py                    # Motor gráfico vetorial da logo HeavyScan e dos 20 diagramas
├── docs/
│   └── images/                        # Pré-visualizações reais de alta resolução das páginas geradas
│       ├── 01_fundamentos_e_papel_fde.png
│       ├── 02_agentes_e_engenharia_harness.png
│       ├── 03_rag_mcp_e_langgraph.png
│       └── 04_seguranca_e_undercover_copilot.png
├── .gitignore
├── LICENSE
└── README.md
```

---

## 💻 Requisitos de Sistema / System Requirements

### 🇧🇷 Português (BR)

| Recurso | 🟢 Mínimo | 🟡 Intermediário | 🔵 Recomendado |
| :--- | :--- | :--- | :--- |
| **CPU** | 1 vCPU x86_64 / ARM64 (1.5 GHz+) | 2 vCPUs (2.2 GHz+) | 4+ vCPUs modernos (3.0 GHz+) |
| **Memória RAM** | 512 MB livres | 1 GB | 2 GB+ |
| **Armazenamento (SSD)** | 50 MB livres | 200 MB SSD | 500 MB+ NVMe SSD |
| **GPU (Opcional)** | Não exigida (renderização 100% CPU) | Não exigida | Não exigida |
| **Sistema Operacional** | Linux (Debian/Ubuntu/Kali), macOS ou Windows | Ubuntu 22.04+ / Debian 12+ / macOS 14+ | Ubuntu 24.04 LTS / Linux Kernel 6.x+ |

#### 📦 Consumo por Componente da Arquitetura
- **Motor Vetorial PDF (`generate_pdf.py` + `ReportLab`):** ~38 MB a ~55 MB de RAM durante a compilação completa das 20 páginas (~0.4s de execução em CPU, 0 MB de VRAM).
- **Módulo de Dados & Diagramas (`src/pages_data.py` + `src/diagrams.py`):** < 15 MB de RAM em memória de processo; artefato final `AI-FDE-em-20-Paginas-PTBR.pdf` com ~2.8 MB.
- **Renderizador Opcional de Previews PNG (`pdftoppm` / `Pillow`):** ~80 MB a ~140 MB de RAM apenas ao exportar lâminas rasterizadas em alta resolução.

#### 🛠️ Dependências de Software
- **Python:** `3.10+`
- **Biblioteca Python:** `reportlab >= 4.0.0`
- **Fontes TrueType UTF-8:** `DejaVu Sans` (`fonts-dejavu-core`) ou `Liberation Sans` (`fonts-liberation`) instaladas no sistema operacional para acentuação nativa em português.

---

### 🇺🇸 English

| Resource | 🟢 Minimum | 🟡 Intermediate | 🔵 Recommended |
| :--- | :--- | :--- | :--- |
| **CPU** | 1 vCPU x86_64 / ARM64 (1.5 GHz+) | 2 vCPUs (2.2 GHz+) | 4+ modern vCPUs (3.0 GHz+) |
| **RAM** | 512 MB free | 1 GB | 2 GB+ |
| **Storage (SSD)** | 50 MB free | 200 MB SSD | 500 MB+ NVMe SSD |
| **GPU (Optional)** | Not required (100% CPU vector build) | Not required | Not required |
| **Operating System** | Linux (Debian/Ubuntu/Kali), macOS, or Windows | Ubuntu 22.04+ / Debian 12+ / macOS 14+ | Ubuntu 24.04 LTS / Linux Kernel 6.x+ |

#### 📦 Resource Usage by Architecture Component
- **Vector PDF Engine (`generate_pdf.py` + `ReportLab`):** ~38 MB to ~55 MB RAM while compiling all 20 pages (~0.4s CPU runtime, 0 MB VRAM).
- **Translation & Flowchart Modules (`src/pages_data.py` + `src/diagrams.py`):** < 15 MB in-process memory footprint; compiled `AI-FDE-em-20-Paginas-PTBR.pdf` output is ~2.8 MB.
- **Optional PNG Preview Renderer (`pdftoppm` / `Pillow`):** ~80 MB to ~140 MB RAM only when exporting high-DPI PNG showcase spreads.

#### 🛠️ Software Dependencies
- **Python:** `3.10+`
- **Python Package:** `reportlab >= 4.0.0`
- **UTF-8 TrueType Fonts:** `DejaVu Sans` (`fonts-dejavu-core`) or `Liberation Sans` (`fonts-liberation`) available on the host OS for full Portuguese diacritics support.

---

## ⚡ Instalação e Execução

```bash
# 1. Clonar o repositório
git clone https://github.com/heavyscan/ai-fde-20-paginas-ptbr.git
cd ai-fde-20-paginas-ptbr

# 2. (Opcional) Criar ambiente virtual e instalar dependência
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 3. Gerar o PDF vetorial traduzido com a logo HeavyScan
python3 generate_pdf.py --output AI-FDE-em-20-Paginas-PTBR.pdf
```

---

## 📖 Uso / CLI

```bash
# Exibir opções de linha de comando
python3 generate_pdf.py --help

# Compilar em um caminho customizado
python3 generate_pdf.py -o ./dist/AI-FDE-HeavyScan-PTBR.pdf
```

Saída esperada:

```text
[OK] PDF gerado com sucesso: AI-FDE-em-20-Paginas-PTBR.pdf (20 páginas, 2839.3 KB)
```

---

## 📄 Licença

Distribuído sob a licença **MIT**. Consulte o arquivo [`LICENSE`](./LICENSE) para mais informações.
