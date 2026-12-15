from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="Portfólio — André Garcia Carmona",
    page_icon="💼",
    layout="wide",
)

BASE_DIR = Path(__file__).resolve().parent
PROFILE_PIC = BASE_DIR / "fotominha.jpg"

PROJECTS = [
    {
        "name": "Pipeline_RAG",
        "category": "IA Aplicada",
        "stack": "Python · Streamlit · LangChain · Qdrant · Groq (Llama 3)",
        "summary": "Sistema RAG multimodal com upload sanitizado, transcrição Whisper e busca semântica vetorial.",
        "url": "https://github.com/Carmonaag/Pipeline_RAG",
    },
    {
        "name": "Pipeline_ETL_Big_Data",
        "category": "Engenharia de Dados",
        "stack": "Apache Airflow · PySpark · BigQuery · Docker · PostgreSQL",
        "summary": "Orquestração de pipelines ETL/ELT e validação de qualidade de dados em larga escala.",
        "url": "https://github.com/Carmonaag/Pipeline_ETL_Big_Data",
    },
    {
        "name": "portfolio-ia-deteccao-fraude",
        "category": "IA Aplicada",
        "stack": "Python · FastAPI · Pydantic · Pytest",
        "summary": "Motor de risco explicável (0–100) com detalhamento por fator e avaliação em lote.",
        "url": "https://github.com/Carmonaag/portfolio-ia-deteccao-fraude",
    },
    {
        "name": "API_de_Recomendacao_com_Machine_Learning",
        "category": "Backend",
        "stack": "FastAPI · Scikit-learn · SQLAlchemy · Redis · MLflow",
        "summary": "API de recomendação híbrida (Collaborative + Content-Based) com cache e predição em lote.",
        "url": "https://github.com/Carmonaag/API_de_Recomendacao_com_Machine_Learning",
    },
    {
        "name": "Dashboard_Analitico_de_Vendas",
        "category": "Engenharia de Dados",
        "stack": "Python · Dash · Plotly · Pandas · Scikit-learn",
        "summary": "Dashboard analítico com KPIs, análise de tendência, previsão de vendas e exportação Excel.",
        "url": "https://github.com/Carmonaag/Dashboard_Analitico_de_Vendas",
    },
    {
        "name": "calculadora-financeira",
        "category": "Web/Desktop",
        "stack": "HTML5 · Tailwind CSS · JavaScript · Chart.js · PWA",
        "summary": "Calculadora de independência financeira com comparação de cenários e funcionamento offline.",
        "url": "https://github.com/Carmonaag/calculadora-financeira",
    },
    {
        "name": "Python-Flet (noteX)",
        "category": "Web/Desktop",
        "stack": "Python · Flet · SQLite",
        "summary": "Aplicativo multiplataforma de anotações com busca instantânea, tags e persistência local.",
        "url": "https://github.com/Carmonaag/Python-Flet",
    },
]

# ---------- SIDEBAR ----------
with st.sidebar:
    if PROFILE_PIC.exists():
        st.image(str(PROFILE_PIC), width=220)
    st.markdown("## 📌 Contato")
    st.markdown("📍 Registro/SP, Brasil · trabalho remoto")
    st.markdown("📧 [andregcarmona@outlook.com](mailto:andregcarmona@outlook.com)")

    st.markdown("---")
    st.markdown("### 🌐 Redes")
    st.markdown("- [LinkedIn](https://www.linkedin.com/in/andre-garcia-carmona/)")
    st.markdown("- [GitHub](https://github.com/Carmonaag)")

# ---------- HEADER ----------
col1, col2 = st.columns([3, 1])
with col1:
    st.title("André Garcia Carmona")
    st.subheader("Engenheiro de Dados Cloud e Desenvolvedor Backend Python Sênior")
    st.write(
        "Mais de 7 anos construindo APIs REST escaláveis, pipelines de dados ETL/ELT e soluções de "
        "**IA aplicada (RAG, LLMs, LangGraph)** em ambientes Cloud (**GCP, AWS e Azure**)."
    )
with col2:
    st.metric("Experiência", "7+ anos")
    st.metric("Disponibilidade", "Imediata (Remoto)")

st.divider()

# ---------- PROJETOS EM DESTAQUE ----------
st.header("🚀 Projetos em Destaque")
categories = sorted({proj["category"] for proj in PROJECTS})
selected_categories = st.multiselect(
    "Filtrar por área:",
    options=categories,
    default=categories,
)

filtered_projects = [p for p in PROJECTS if p["category"] in selected_categories]
if not filtered_projects:
    st.info("Selecione ao menos uma área para visualizar os projetos.")
else:
    cols = st.columns(2)
    for idx, proj in enumerate(filtered_projects):
        with cols[idx % 2]:
            with st.container(border=True):
                st.subheader(proj["name"])
                st.caption(f"{proj['category']} · {proj['stack']}")
                st.write(proj["summary"])
                st.markdown(f"[Ver repositório no GitHub]({proj['url']})")

st.divider()

# ---------- EXPERIÊNCIA ----------
st.header("💼 Experiência Profissional")
experiencias = [
    {
        "empresa": "Accenture Brasil",
        "cargo": "Analista Desenvolvedor Python Pleno",
        "periodo": "Dez. 2024 – Set. 2025",
        "desc": [
            "Desenvolvimento de soluções em Python para automação e integração de sistemas.",
            "Criação de APIs com Flask/FastAPI e deploy em ambientes escaláveis no GCP.",
            "Integrações com Pipefy para automação de fluxos internos e análise de dados.",
        ],
    },
    {
        "empresa": "Minsait Consultoria",
        "cargo": "Infraestrutura & Segurança",
        "periodo": "Jan. 2023 – Jun. 2024",
        "desc": [
            "Administração de plataforma OutSystems (Service Center, Lifetime).",
            "Atuação com .NET, SQL, IIS, Tomcat, Apache e segurança (CyberArk, BeyondInsight).",
        ],
    },
    {
        "empresa": "MultFacil",
        "cargo": "Analista de Suporte Jr",
        "periodo": "Fev. 2021 – Dez. 2022",
        "desc": [
            "Levantamento de requisitos, correções de bugs e evolução de funcionalidades.",
            "Consultoria e treinamentos sobre uso do sistema em municípios.",
        ],
    },
    {
        "empresa": "Carmonex",
        "cargo": "Desenvolvedor de Sistemas",
        "periodo": "Dez. 2017 – Jan. 2021",
        "desc": [
            "Desenvolvimento em Python, OutSystems, Angular e PHP.",
            "Integração de APIs, testes automatizados e metodologias ágeis.",
        ],
    },
]

for exp in experiencias:
    st.subheader(f"{exp['cargo']} — {exp['empresa']}")
    st.caption(exp["periodo"])
    for item in exp["desc"]:
        st.write(f"- {item}")
    st.write("")

# ---------- FORMAÇÃO E CERTIFICAÇÕES ----------
col_edu, col_stack = st.columns(2)
with col_edu:
    st.header("🎓 Formação & Certificações")
    st.write("- Pós-graduação em IA e Machine Learning — XP Educação / IGTI")
    st.write("- MBA em Data Science & Big Data")
    st.write("- Pós-graduação em Big Data")
    st.write("- Tecnologia em Análise e Desenvolvimento de Sistemas — UNISA")
    st.write("- Microsoft Certified: Azure Data Fundamentals (DP-900)")

with col_stack:
    st.header("⚙️ Stack Principal")
    st.write("- **Dados:** PySpark, SQL, BigQuery, Airflow, Pandas, S3/Athena")
    st.write("- **Backend:** Python, FastAPI, Django REST, Flask, Docker, CI/CD")
    st.write("- **IA Aplicada:** RAG, LLMs, LangGraph, Qdrant, Scikit-learn")
    st.write("- **Cloud:** GCP, AWS e Azure")
