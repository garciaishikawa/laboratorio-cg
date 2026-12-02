
import streamlit as st
import numpy as np

st.title("Laboratório de Computação Gráfica")
st.write("Aluno: Gustavo Garcia Ishikawa")
st.write("Meu primeiro aplicativo com Streamlit!")

st.subheader("Matriz aleatória")

tamanho = st.slider("Tamanho da matriz", 1, 10, 5)

matriz = np.random.randint(0, 256, (tamanho, tamanho))

st.write("Matriz gerada:")
st.write(matriz)
