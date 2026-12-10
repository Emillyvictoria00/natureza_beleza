import streamlit as st
from datetime import datetime
import firebase_admin
from firebase_admin import credentials, firestore

# ==========================================
# CONFIGURAÇÃO DO SITE
# ==========================================
st.set_page_config(
    page_title="Beleza da Natureza",
    page_icon="🌿",
    layout="wide"
)

# ==========================================
# CONEXÃO COM O FIREBASE
# ==========================================
if not firebase_admin._apps:
    # Coloque o caminho correto do seu arquivo JSON do Firebase
    cred = credentials.Certificate("sua-chave-firebase.json")
    firebase_admin.initialize_app(cred)

db = firestore.client()

# ==========================================
# ESTILO VISUAL (FUNDO PRETO, VERDE E AZUL)
# ==========================================
st.markdown("""
<style>
    /* Fundo principal preto */
    .stApp {
        background-color: #090d0b;
        color: #e0e6e4;
    }

    /* Título principal em degradê Verde e Azul */
    h1 {
        background: linear-gradient(90deg, #2ecc71, #00d2ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        padding-bottom: 0.3rem;
    }

    /* Subtítulos em Verde Esmeralda e Azul Ciano */
    h2 {
        color: #2ecc71 !important;
        font-weight: bold;
    }
    
    h3 {
        color: #00d2ff !important;
        font-weight: bold;
    }

    /* Textos gerais em branco suave */
    p, li, label, .stMarkdown {
        color: #e0e6e4 !important;
    }

    /* Menu lateral escuro */
    section[data-testid="stSidebar"] {
        background-color: #0d1512;
        border-right: 1px solid #1f3a32;
    }

    /* Cartões das publicações e formulários */
    div[data-testid="stVerticalBlockBorderWrapper"], div[data-testid="stForm"] {
        background-color: #111b18;
        border: 1px solid #1f3a32 !important;
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 4px 20px rgba(0, 210, 255, 0.08);
    }

    /* Campos de entrada (Pesquisa e Formulário) */
    input, textarea, select {
        background-color: #090d0b !important;
        color: #ffffff !important;
        border: 1px solid #2ecc71 !important;
        border-radius: 8px !important;
    }

    /* Botão Enviar com degradê Verde e Azul */
    div.stButton > button, div[data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(90deg, #2ecc71, #00d2ff);
        color: #090d0b !important;
        border-radius: 12px;
        font-weight: 800;
        padding: 0.6rem 1.5rem;
        border: none;
        transition: transform 0.2s, box-shadow 0.2s;
    }

    div.stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover {
        transform: scale(1.03);
        box-shadow: 0 0 15px rgba(46, 204, 113, 0.6);
    }

    /* Imagens arredondadas */
    .stImage img {
        border-radius: 12px;
        border: 1px solid #1f3a32;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# INFORMAÇÕES DO PROJETO
# ==========================================
NOME_SITE = "🌿 Beleza da Natureza"
DESCRICAO = "Explorando as maravilhas do nosso planeta: florestas, oceanos, montanhas e biodiversidade."

# ALTERE 'Seu nome' para o seu nome real
AUTOR_PROJETO = "SEU NOME"

POSTS = [
    {
        "titulo": "🌳 Florestas: Os Pulmões do Mundo",
        "autor": AUTOR_PROJETO,
        "imagem": "floresta1.jpg", # Use a imagem da floresta com neblina ou a paisagem do rio
        "texto": """
        As florestas produzem **oxigênio** para respirarmos, regulam o ciclo da **água**, abrigam mais de **80%** das espécies terrestres e armazenam carbono, ajudando no equilíbrio do clima do planeta.
        
        📍 **Curiosidade:** A **Floresta Amazônica** é a maior floresta tropical do mundo! Abrange cerca de 5,5 milhões de km² e cria sua própria chuva através do vapor liberado pelas árvores.
        """
    },
    {
        "titulo": "🌊 Oceanos: O Coração Azul do Planeta",
        "autor": AUTOR_PROJETO,
        "imagem": "oceano.jpg", # Imagem da praia ao pôr do sol
        "texto": """
        Os oceanos cobrem **71%** da superfície da Terra, produzem mais de **50% do oxigênio** que respiramos e regulam a temperatura global.
        
        🐢 **Uma verdade fascinante:** Apenas cerca de **5% dos oceanos** do mundo foram explorados. Sabemos mais sobre a superfície da Lua do que sobre os oceanos da nossa própria casa! Além disso, eles abrigam a **baleia-azul**, o maior animal que já existiu na Terra (chegando a 30 metros!).
        """
    },
    {
        "titulo": "⛰️ Montanhas: Gigantes da Terra",
        "autor": AUTOR_PROJETO,
        "imagem": "montanha.jpg", # Imagem das montanhas nevadas
        "texto": """
        As montanhas são as **torres de água** do mundo — abrigam quase todo o gelo do planeta, influenciam o clima e os ventos e são lar de espécies únicas.
        
        📏 **Você sabia?** O **Monte Everest** é a montanha mais alta acima do nível do mar (**8.848 metros**). Porém, se contarmos da base ao topo, a maior é o **Mauna Kea**, no Havaí, pois a maior parte dele fica debaixo d'água!
        """
    },
    {
        "titulo": "🌸 Curiosidades da Natureza",
        "autor": AUTOR_PROJETO,
        "imagem": "arvore_curiosidade.jpg", # Imagem da árvore com raízes grandes e sol
        "texto": """
        - **Plantas que se comunicam:** As plantas conseguem sentir o ambiente ao redor — algumas até emitem sons ultrassônicos quando precisam de água!
        - **O planeta se recupera:** Quando cuidamos bem da natureza, ela tem uma capacidade incrível de se regenerar e crescer ainda mais forte. 💚
        """
    }
]

# ==========================================
# CABEÇALHO
# ==========================================
st.title(NOME_SITE)
st.write(DESCRICAO)
st.divider()

# ==========================================
# MENU DE NAVEGAÇÃO
# ==========================================
with st.sidebar:
    st.header("🌿 Menu")

    pagina = st.radio(
        "Escolha uma página:",
        ["Início", "Sobre", "Participação & Contato"]
    )

    st.divider()
    st.info("💡 *'A natureza não é um lugar para visitar. É o lar.'* — Wendell Berry")
    st.write("Projeto Final 2026")
    st.write("GRACE ICMC USP")

# ==========================================
# PÁGINA INICIAL
# ==========================================
if pagina == "Início":

    st.header("💚 Bem-vindo ao nosso passeio pela Terra!")

    # Imagem de destaque na página inicial
    st.image("inicio.jpg", caption="A natureza é nossa maior riqueza", use_container_width=True)

    st.write(
        "O nosso planeta é incrível — cheio de florestas exuberantes, oceanos misteriosos, "
        "montanhas majestosas e uma biodiversidade fascinante. Use a barra abaixo para pesquisar "
        "ou role a página para explorar cada ecossistema!"
    )

    st.subheader("🔍 Explorar Publicações")

    # Campo de pesquisa do template
    pesquisa = st.text_input("Pesquisar por tema (ex: Florestas, Oceanos, Montanhas):")

    for post in POSTS:
        # Verifica se a publicação corresponde à pesquisa (no título ou no texto)
        if pesquisa.lower() in post["titulo"].lower() or pesquisa.lower() in post["texto"].lower():
            with st.container(border=True):
                st.image(post["imagem"], use_container_width=True)
                st.subheader(post["titulo"])
                st.caption("Publicado por: " + post["autor"])
                st.markdown(post["texto"])

# ==========================================
# PÁGINA SOBRE
# ==========================================
elif pagina == "Sobre":

    st.header("🌍 Sobre o projeto")

    st.write(
        "Este projeto foi desenvolvido como atividade final "
        "do **Curso de Programação Web para Meninas (GRACE ICMC USP)**."
    )

    st.subheader("🎯 Objetivo")

    st.write(
        "O objetivo do site **Beleza da Natureza** é despertar a curiosidade e a consciência ambiental, "
        "mostrando dados fascinantes sobre os principais ecossistemas do planeta e incentivando a preservação "
        "da vida terrestre e marinha."
    )

    st.subheader("👩‍💻 Sobre a autora")

    st.write(
        f"Meu nome é **{AUTOR_PROJETO}** e este é o meu projeto final de programação web, "
        "construído com Python, Streamlit e banco de dados em nuvem (Firebase)."
    )

# ==========================================
# PÁGINA CONTATO E PARTICIPAÇÃO (FIREBASE)
# ==========================================
elif pagina == "Participação & Contato":

    st.header("📝 Formulário de Participação")

    st.write("Deixe sua opinião sobre a preservação da natureza e participe do projeto!")

    with st.form("formulario_participantes", clear_on_submit=True):
        nome = st.text_input("Nome completo:")
        idade = st.number_input("Idade:", min_value=0, max_value=120, step=1)
        turma = st.text_input("Turma / Série:")
        email = st.text_input("E-mail:")
        opiniao = st.selectbox(
            "Você considera importante preservar a vida na água e nas florestas?",
            ["Sim", "Não", "Talvez"]
        )
        comentario = st.text_area("Deixe sua opinião ou sugestão sobre o projeto:")
        
        enviar = st.form_submit_button("Enviar participação")

        if enviar:
            if nome and email and comentario:
                try:
                    db.collection("formulario").add({
                        "nome": nome,
                        "idade": idade,
                        "turma": turma,
                        "email": email,
                        "opiniao": opiniao,
                        "comentario": comentario,
                        "data_envio": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
                    })
                    st.success("✅ Informações enviadas e salvas no banco de dados com sucesso!")
