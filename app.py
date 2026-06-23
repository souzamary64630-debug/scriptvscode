import streamlit as st
import random

# ---------------------------------
# Configuração da página
# ---------------------------------
st.set_page_config(
    page_title="Controle de Canalização",
    page_icon="📦",
    layout="wide"
)

st.title("📦 Controle de Canalização")

# ---------------------------------
# Banco de dados temporário
# ---------------------------------
if "canalizacoes" not in st.session_state:
    st.session_state.canalizacoes = {}

if "historico" not in st.session_state:
    st.session_state.historico = []

# ---------------------------------
# Função para gerar pacotes
# ---------------------------------
def gerar_pacotes():
    quantidade = random.randint(5, 20)
    pacotes = [
        f"PK{random.randint(100000, 999999)}"
        for _ in range(quantidade)
    ]
    return pacotes

# ---------------------------------
# Criar canalização
# ---------------------------------
st.header("Criar canalização")

if st.button("Gerar Canalização de Teste"):
    codigo = f"CAN{random.randint(100000, 999999)}"
    st.session_state.canalizacoes[codigo] = gerar_pacotes()
    st.success(f"Canalização criada: {codigo}")

# ---------------------------------
# Mostrar canalizações existentes
# ---------------------------------
st.header("Canalizações cadastradas")

if st.session_state.canalizacoes:
    for canal, pacotes in st.session_state.canalizacoes.items():
        with st.expander(f"{canal} ({len(pacotes)} pacotes)"):
            for pacote in pacotes:
                st.write(f"- {pacote}")
else:
    st.info("Nenhuma canalização criada ainda.")

# ---------------------------------
# Consultar canalização
# ---------------------------------
st.header("Consultar canalização")

consultar = st.text_input("Digite a canalização")

if consultar:
    if consultar in st.session_state.canalizacoes:
        pacotes = st.session_state.canalizacoes[consultar]

        st.success("Canalização encontrada")
        st.metric("Quantidade de Pacotes", len(pacotes))

        st.write("### Pacotes da canalização")
        for pacote in pacotes:
            st.write(f"- {pacote}")

        if consultar not in st.session_state.historico:
            st.session_state.historico.append(consultar)
    else:
        st.error("Canalização origem não encontrada")

# ---------------------------------
# Transferir pacotes
# ---------------------------------
st.header("Transferir pacotes entre canalizações")

canalizacoes_disponiveis = list(st.session_state.canalizacoes.keys())

if len(canalizacoes_disponiveis) < 2:
    st.warning("Você precisa ter pelo menos 2 canalizações criadas para fazer transferência.")
else:
    col1, col2 = st.columns(2)

    with col1:
        origem = st.selectbox("Canalização de origem", canalizacoes_disponiveis)

    with col2:
        destinos = [c for c in canalizacoes_disponiveis if c != origem]
        destino = st.selectbox("Canalização de destino", destinos)

    pacotes_origem = st.session_state.canalizacoes[origem]

    if pacotes_origem:
        pacotes_selecionados = st.multiselect(
            "Selecione os pacotes para transferir",
            pacotes_origem
        )

        if st.button("Transferir Pacotes"):
            if not pacotes_selecionados:
                st.warning("Selecione pelo menos um pacote para transferir.")
            else:
                # Remove da origem
                for pacote in pacotes_selecionados:
                    if pacote in st.session_state.canalizacoes[origem]:
                        st.session_state.canalizacoes[origem].remove(pacote)

                # Adiciona no destino
                st.session_state.canalizacoes[destino].extend(pacotes_selecionados)

                st.success(
                    f"{len(pacotes_selecionados)} pacote(s) transferido(s) de {origem} para {destino}."
                )

                # Histórico da operação
                st.session_state.historico.append(
                    f"Transferência: {origem} → {destino} | Pacotes: {', '.join(pacotes_selecionados)}"
                )

                st.rerun()
    else:
        st.warning("A canalização de origem não possui pacotes para transferir.")

# ---------------------------------
# Histórico
# ---------------------------------
st.header("Histórico")

if st.session_state.historico:
    for item in st.session_state.historico:
        st.write(f"- {item}")
else:
    st.info("Nenhuma ação registrada ainda.")