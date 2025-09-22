# app.py
import streamlit as st
from pathlib import Path

# ---------- CONFIG ----------
st.set_page_config(page_title="Portfólio — André Garcia Carmona",
                   page_icon="💼", layout="wide")

# ---------- FILES ----------
PDF_FILE = "Curriculo - André Garcia Carmona.pdf"
PROFILE_PIC = "fotominha.jpg"

# ---------- SIDEBAR ----------
with st.sidebar:
    st.image(PROFILE_PIC, width=220)
    st.markdown("## 📌 Contato")
    st.markdown("📍 Registro, São Paulo – Brasil")
    st.markdown("📧 [andregcarmona@outlook.com](mailto:andregcarmona@outlook.com)")
    st.markdown("📞 (13) 99744-7583")

    # Download do currículo
    pdf_path = Path(PDF_FILE)
    if pdf_path.exists():
        with open(pdf_path, "rb") as f:
            st.download_button(
                "📄 Baixar currículo",
                f,
                file_name=pdf_path.name,
                mime="application/pdf"
            )

    st.markdown("---")
    st.markdown("### 🌐 Redes")
    st.markdown("- [LinkedIn](#) _(adicione seu link)_")
    st.markdown("- [GitHub](#) _(adicione seu link)_")

# ---------- HEADER ----------
col1, col2 = st.columns([3, 1])
with col1:
    st.title("André Garcia Carmona")
    st.subheader("Analista Desenvolvedor Python | Infraestrutura | Automação | Análise de Dados")
    st.write(
        "Profissional com experiência significativa em **desenvolvimento de software**, "
        "**automação de processos**, **integrações de sistemas** e **análise de infraestrutura**. "
        "Atuação com Python (Flask, FastAPI), GCP, Pipefy e práticas de entrega contínua. "
        "Experiência também com Outsystems, Linux, segurança e metodologias ágeis."
    )
with col2:
    st.metric("Anos de experiência", "7+")
    st.metric("Disponibilidade", "A combinar")

st.write("---")

# ---------- SOBRE ----------
st.header("👨‍💻 Sobre mim")
st.write(
    "Ao longo da minha carreira, acumulei experiência em **Python, JavaScript, SQL e Outsystems**, "
    "atuando em projetos de automação e integração de sistemas. Desenvolvi APIs REST com Flask/FastAPI, "
    "implementei integrações com Pipefy, e participei de iniciativas de análise de dados e machine learning. "
    "Tenho experiência em **infraestrutura e segurança**, com atuação em plataformas Outsystems, AWS, Azure e GCP."
)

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
            "Integrações com Pipefy para automação de fluxos internos e análise de dados."
        ]
    },
    {
        "empresa": "Minsait Consultoria",
        "cargo": "Junior Infraestrutura Engineer",
        "periodo": "Jan. 2023 – Jun. 2024",
        "desc": [
            "Administração de plataforma Outsystems (Service Center, Lifetime).",
            "Atuação com .NET, SQL, IIS, Tomcat, Apache e segurança (CyberArk, BeyondInsight)."
        ]
    },
    {
        "empresa": "MultFacil",
        "cargo": "Analista de Suporte Jr",
        "periodo": "Fev. 2021 – Dez. 2022",
        "desc": [
            "Levantamento de requisitos, correções de bugs e adição de funcionalidades.",
            "Consultoria e treinamentos sobre uso do sistema em municípios."
        ]
    },
    {
        "empresa": "Carmonex",
        "cargo": "Desenvolvedor de Sistemas",
        "periodo": "Dez. 2017 – Jan. 2021",
        "desc": [
            "Desenvolvimento em Outsystems, Python, Angular e PHP.",
            "Integração de APIs, testes automatizados e metodologias ágeis."
        ]
    }
]

for exp in experiencias:
    st.subheader(f"{exp['cargo']} — {exp['empresa']}")
    st.caption(exp["periodo"])
    for d in exp["desc"]:
        st.write(f"- {d}")
    st.write("")

# ---------- FORMAÇÃO ----------
col1, col2 = st.columns(2)
with col1:
    st.header("🎓 Formação")
    st.write("- Pós-graduação em Inteligência Artificial (XP Educação) — Cursando")
    st.write("- Superior em Análise e Desenvolvimento de Sistemas — UNISA")
    st.write("- Técnico em Informática — ETEC Registro")
with col2:
    st.header("📚 Cursos")
    st.write("- React do Zero ao Avançado — 2024")
    st.write("- SQL para Análise de Dados — EBAC — 2024")
    st.write("- Análise de Dados na Prática — Sigmoidal — 2024")
    st.write("- Dashboard Interativos com Python — Asimov Academy — 2023")
    st.write("- Curso Linux Total e Security — Udemy — 2022")

# ---------- HABILIDADES ----------
st.header("⚙️ Habilidades")
skills = [
    "Python", "Flask", "FastAPI", "SQL", "Linux", "JavaScript", "Node.js",
    "Outsystems", "GCP", "AWS", "Azure", "Automação de Processos", "Análise de Dados"
]
for s in skills:
    st.markdown(f"- {s}")

st.write("---")
# st.markdown("💡 *Este portfólio foi gerado a partir do currículo enviado.*")
