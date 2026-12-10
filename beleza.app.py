import streamlit as st
import firebase_admin
from firebase_admin import credentials, firestore

# ------------------- CONFIGURAÇÕES -------------------
st.set_page_config(
    page_title="Beleza da Natureza",
    page_icon="🌿",
    layout="wide"
)

# ------------------- CONEXÃO FIREBASE -------------------
if not firebase_admin._apps:
    # Coloque o nome exato do seu arquivo JSON de credenciais do Firebase
    cred = credentials.Certificate("sua-chave-firebase.json")
    firebase_admin.initialize_app(cred)

db = firestore.client()

# ------------------- ESTILO VISUAL (TEMA ESCURO VERDE & AZUL) -------------------
st.markdown("""
<style>
    /* Fundo principal preto profundo */
    .stApp {
        background-color: #090d0b;
        color: #e0e6e4;
    }

    /* Título principal com degradê Verde e Azul */
    h1 {
        background: linear-gradient(90deg, #2ecc71, #00d2ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        padding-bottom: 0.5rem;
    }

    /* Subtítulos alternando entre Verde Esmeralda e Azul Ciano */
    h2, .subtitulo {
        color: #2ecc71 !important;
        font-weight: bold;
    }
    
    h3 {
        color: #00d2ff !important;
        font-weight: bold;
    }

    .subtitulo {
        font-size: 1.6rem;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }

    /* Textos gerais e listas em branco suave */
    p, li, label, .stMarkdown {
        color: #e0e6e4 !important;
    }

    /* Barra lateral (Sidebar) escura com borda neon sutil */
    section[data-testid="stSidebar"] {
        background-color: #0d1512;
        border-right: 1px solid #1f3a32;
    }

    /* Estilização do Formulário (Cartão escuro com borda azul/verde) */
    div[data-testid="stForm"] {
        background-color: #111b18;
        border: 1px solid #2ecc71;
        border-radius: 16px;
        padding: 2rem;
        box-shadow: 0 4px 20px rgba(0, 210, 255, 0.1);
    }

    /* Campos de texto do formulário */
    input, textarea, select {
        background-color: #090d0b !important;
        color: #ffffff !important;
        border: 1px solid #1f3a32 !important;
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

    /* Bordas arredondadas e sombra suave nas imagens */
    .stImage img {
        border-radius: 14px;
        border: 1px solid #1f3a32;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.6);
    }

    /* Caixas de aviso (st.info / st.success) */
    div[data-testid="stAlert"] {
        background-color: #111b18;
        border-left: 5px solid #00d2ff;
        color: #e0e6e4;
    }
</style>
""", unsafe_allow_html=True)

# ------------------- MENU -------------------
menu = st.sidebar.selectbox(
    "🌿 Navegação",
    ["🏠 Início", "🌳 Florestas", "🌊 Oceanos", "⛰️ Montanhas", "🌸 Curiosidades"]
)

# ------------------- PÁGINAS -------------------
if menu == "🏠 Início":
    st.title("🌿 Beleza da Natureza")
    st.subheader("Explorando as maravilhas do nosso planeta")
    
    # Salve a 1ª imagem enviada como 'inicio.jpg'
    st.image("inicio.jpg", caption="A natureza é nossa maior riqueza", use_container_width=True)
    
    st.write("""
    ## 💚 Bem-vindo ao nosso passeio!
    O nosso planeta é incrível — cheio de florestas exuberantes, oceanos misteriosos, montanhas majestosas e uma biodiversidade que nos deixa de queixo caído.
    
    Este espaço foi criado para você conhecer e se apaixonar um pouco mais pelas maravilhas da Terra. 🌍✨
    
    ---
    🔍 **Use o menu ao lado** para explorar cada categoria!
    """)
    st.info("💡 *'A natureza não é um lugar para visitar. É o lar.'* — Wendell Berry")

elif menu == "🌳 Florestas":
    st.title("🌳 Florestas: Os Pulmões do Mundo")
    col1, col2 = st.columns(2)
    with col1:
        # Salve a 2ª imagem enviada como 'floresta1.jpg'
        st.image("floresta1.jpg", caption="Florestas Tropicais e Temperadas", use_container_width=True)
    with col2:
        # Salve a 3ª imagem enviada como 'floresta2.jpg'
        st.image("floresta2.jpg", caption="Floresta Boreal e Lagos", use_container_width=True)
        
    st.markdown("""
    ### 🌲 Por que as florestas são tão importantes?
    - 🌳 Produzem **oxigênio** para respirarmos
    - 💧 Regulam o ciclo da **água**
    - 🏠 Abrigam mais de **80%** das espécies terrestres
    - 🛡️ Protegem o solo contra erosão
    - 🌍 Armazenam carbono, ajudando no clima do planeta

    ### 📍 Curiosidade:
    A **Floresta Amazônica** é a maior floresta tropical do mundo! Abrange cerca de 5,5 milhões de km² e abriga milhões de espécies que ainda nem foram descobertas. 🌎
    """)

elif menu == "🌊 Oceanos":
    st.title("🌊 Oceanos: O Coração Azul do Planeta")
    
    # Salve a 4ª imagem enviada como 'oceano.jpg'
    st.image("oceano.jpg", caption="Oceano — fonte de vida", use_container_width=True)
    
    st.markdown("""
    ### 🐚 O que você precisa saber:
    - Cobrem **71%** da superfície da Terra
    - Produzem mais de **50% do oxigênio** que respiramos
    - Regulam a temperatura global
    - Abrigam uma biodiversidade impressionante
    - São responsáveis por grande parte do clima do planeta

    ### 🐢 Uma verdade fascinante:
    Apenas cerca de **5% dos oceanos** do mundo foram explorados. Isso significa que sabemos mais sobre a superfície da Lua do que sobre os oceanos da nossa própria casa!
    """)

elif menu == "⛰️ Montanhas":
    st.title("⛰️ Montanhas: Gigantes da Terra")
    
    # Salve a 5ª imagem enviada como 'montanha.jpg'
    st.image("montanha.jpg", caption="Montanhas nevadas — majestosas", use_container_width=True)
    
    st.markdown("""
    ### 🏔️ As montanhas são essenciais para nós:
    - São as **torres de água** do mundo - abrigam quase todo o gelo do planeta
    - Influenciam o clima e os ventos
    - São lar de povos tradicionais e espécies únicas
    - Representam desafio, beleza e força

    ### 📏 Você sabia?
    O **Monte Everest** é a montanha mais alta do mundo acima do nível do mar: **8.848 metros!** 
    Mas a montanha mais alta do mundo inteiro, se contarmos da base ao topo, é o **Mauna Kea**, no Havaí — a maior parte dela está debaixo d'água! 🌊⛰️
    """)

elif menu == "🌸 Curiosidades":
    st.title("🌸 Curiosidades da Natureza")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Plantas incríveis")
        # Salve a 6ª imagem enviada como 'arvore_curiosidade.jpg'
        st.image("arvore_curiosidade.jpg", use_container_width=True)
        st.write("As plantas conseguem sentir o ambiente ao redor — algumas até emitem sons quando precisam de água!")
        st.divider()
        
        st.markdown("### O maior ser vivo")
        st.write("A **baleia-azul** é o maior animal que já existiu na Terra — chega a 30 metros de comprimento!")
        
    with col2:
        st.markdown("### A floresta que chove")
        st.write("A Floresta Amazônica cria sua própria chuva — as árvores liberam vapor que forma nuvens!")
        st.divider()
        
        st.markdown("### O planeta se recupera")
        st.write("Quando cuidamos bem da natureza, ela tem uma capacidade incrível de se recuperar e crescer ainda mais forte. 💚")
        
    st.divider()
    st.success("💚 Cuide da natureza, como ela cuida de você!")
    st.caption("Projeto Beleza da Natureza | 2026")

# ------------------- FORMULÁRIO -------------------
st.divider()
st.markdown("<div class='subtitulo'>📝 Formulário de Participação</div>", unsafe_allow_html=True)

with st.form("formulario_participantes", clear_on_submit=True):
    nome = st.text_input("Nome completo:")
    idade = st.number_input("Idade:", min_value=0, max_value=120, step=1)
    turma = st.text_input("Turma / Série:")
    email = st.text_input("E-mail:")
    opiniao = st.selectbox(
        "Você considera importante preservar a vida na água?",
        ["Sim", "Não", "Talvez"]
    )
    comentario = st.text_area("Deixe sua opinião ou sugestão sobre o projeto:")
    enviar = st.form_submit_button("Enviar")

# ------------------- RESPOSTA AO ENVIO -------------------
if enviar:
    if not nome.strip():
        st.warning("⚠️ Por favor, preencha o seu nome antes de enviar.")
    else:
        try:
            db.collection("formulario").add({
                "nome": nome,
                "idade": idade,
                "turma": turma,
                "email": email,
                "opiniao": opiniao,
                "comentario": comentario
            })
            st.success("✅ Informações enviadas com sucesso!")
            st.write("*Resumo das informações:*")
            st.write(f"👤 Nome: {nome}")
            st.write(f"🎂 Idade: {idade}")
            st.write(f"🏫 Turma: {turma}")
            st.write(f"📧 E-mail: {email}")
            st.write(f"🌊 Importância da preservação: {opiniao}")
            st.write(f"💬 Comentário: {comentario}")
            st.balloons()
        except Exception as e:
            st.error(f"Erro ao salvar no Firebase: {e}")

