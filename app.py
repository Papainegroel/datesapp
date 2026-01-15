import streamlit as st
import pandas as pd

# Estado inicial
if 'dates' not in st.session_state:
    st.session_state.dates = pd.DataFrame(
        columns=['ID', 'Lugar', 'Categoria', 'Cidade', 'Nota', 'Observacao']
    )

st.title("❤️ Nosso Mapa de Dates")

menu = ["Cadastrar Lugar", "Ver Lugares"]
opcao = st.sidebar.selectbox("Menu", menu)

# ================= CADASTRAR =================
if opcao == "Cadastrar Lugar":
    st.subheader("Adicionar novo date")

    with st.form("form_date"):
        lugar = st.text_input("Nome do lugar")
        categoria = st.selectbox(
            "Categoria",
            ["Restaurante", "Bar", "Cinema", "Parque", "Viagem", "Outro"]
        )
        cidade = st.text_input("Cidade")
        nota = st.slider("Nota", 0, 10, 5)
        obs = st.text_area("Observação")
        submit = st.form_submit_button("Salvar")

        if submit:
            novo = pd.DataFrame(
                [[
                    len(st.session_state.dates) + 1,
                    lugar,
                    categoria,
                    cidade,
                    nota,
                    obs
                ]],
                columns=st.session_state.dates.columns
            )
            st.session_state.dates = pd.concat(
                [st.session_state.dates, novo],
                ignore_index=True
            )
            st.success("Date cadastrado ❤️")

# ================= VISUALIZAR =================
elif opcao == "Ver Lugares":
    st.subheader("Lugares já visitados")

    if not st.session_state.dates.empty:
        categorias = ["Todas"] + list(
            st.session_state.dates['Categoria'].unique()
        )
        filtro = st.selectbox("Filtrar por categoria", categorias)

        if filtro != "Todas":
            df = st.session_state.dates[
                st.session_state.dates['Categoria'] == filtro
            ]
        else:
            df = st.session_state.dates

        st.dataframe(df, use_container_width=True)

        st.metric("📍 Total de lugares", len(df))
        st.metric("⭐ Nota média", round(df['Nota'].mean(), 1))
    else:
        st.info("Nenhum lugar cadastrado ainda.")
