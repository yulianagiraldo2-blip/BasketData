import streamlit as st
from src.comun import iniciar,partidos,ROOT,pie_pagina
iniciar('Inicio')
st.image(str(ROOT/'assets/banner.png'),use_container_width=True)
st.header('Bienvenido a BasketData')
st.write('Explora, analiza y juega con datos históricos de partidos de la NBA.')
d=partidos(); a,b,c=st.columns(3)
a.metric('Partidos',len(d)); b.metric('Equipos',len(set(d.local)|set(d.visitante))); c.metric('Temporadas',d.temporada.nunique())
for col,path,label,desc in zip(st.columns(3),['pages/explorar.py','pages/jugar.py','pages/mis_datos.py'],['Explorar','Jugar','Mis datos'],['Consulta partidos y estadísticas.','Adivina el jugador.','Revisa tu progreso.']):
    with col:
        with st.container(border=True):
            st.subheader(label); st.write(desc); st.page_link(path,label='Abrir '+label)
st.divider()
st.header("Acerca de mí")

col_foto, col_texto = st.columns([1, 3], gap="large")

with col_foto:
    st.image(
        str(ROOT / "assets/foto_estudiante_1.jpg"),
        width=275
    )

with col_texto:
    st.subheader("Yuliana Giraldo")
    st.caption("Estudiante de Ingeniería Industrial · UDEA")
    st.write(
        "Soy una estudiante centrada en las metas propuestas "
        "y capaz de encontrar soluciones a la brevedad. "
        "Busco nuevos retos para adquirir nuevas experiencias."
    )

st.divider()
st.subheader('Créditos y licencias'); st.markdown('Fuente: [NBA Games — Nathan Lauga, Kaggle](https://www.kaggle.com/datasets/nathanlauga/nba-games). Licencia pendiente de confirmación.')

pie_pagina()
