import streamlit as st
import firebase_admin
from firebase_admin import credentials, firestore

# ------------------- CONFIGURAÇÕES -------------------
# Deve ser sempre o primeiro comando Streamlit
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

# ------------------- ESTILO VISUAL -------------------
st.markdown("""
<style>
    .stApp {
        background-color: #f8fffa;
    }
    h1, h2, h3, .subtitulo {
        color: #2d6a4f;
        font-weight: bold;
    }
    .subtitulo {
        font-size: 1.5rem;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    div.stButton > button {
        background-color: #40916c;
        color: white;
        border-radius: 12px;
        font-weight: bold;
        padding: 0.5rem 1.2rem;
        border: none;
    }
    div.stButton > button:hover {
        background-color: #2d6a4f;
    }
    .stImage img {
        border-radius: 12px;
    }
    section[data-testid="stSidebar"] {
        background-color: #e8f5e9;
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
