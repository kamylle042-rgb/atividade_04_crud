import streamlit as st

def Create(cursor, conexao):
    st.subheader("Cadastro de novo aluno")

    nome = st.text_input("Nome do aluno:")
    profissao = st.text_input("Profissão:")
    nascimento = st.text_input("Data de nascimento (AAAA-MM-DD):")
    sexo = st.selectbox("Sexo:", ["M", "F"])
    peso = st.number_input("Peso:", min_value=0.0)
    altura = st.number_input("Altura:", min_value=0.0)
    nacionalidade = st.text_input("Nacionalidade:", value="Brasil")

    if st.button("Cadastrar Aluno"):

        if nome != "":
            comando = """INSERT INTO alunos
            (nome, profissao, nascimento, sexo, peso, altura, nacionalidade)
            VALUES (%s, %s, %s, %s, %s, %s, %s)"""

            cursor.execute(comando, (
                nome,
                profissao or None,
                nascimento or None,
                sexo,
                peso if peso > 0 else None,
                altura if altura > 0 else None,
                nacionalidade
            ))

            conexao.commit()

            st.success("Aluno cadastrado com sucesso!")

        else:
            st.error("Informe o nome do aluno.")