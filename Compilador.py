import streamlit as st

referencias_linguagens = {
    "C#": {
        "using System": 5,
        "Console.WriteLine": 5,
        "namespace": 4,
        "static void Main": 5,
        "string[] args": 2,
        "public class": 1,
        "void": 1
    },

    "Java": {
        "public static void main": 6,
        "System.out.println": 6,
        "String[] args": 4,
        "public class": 1,
        "void": 1,
        "new ": 1
    },

    "Python": {
        "def ": 5,
        "print(": 4,
        "import ": 2,
        "from ": 2,
        "elif": 3,
        "self": 3,
        "None": 4,
        "True": 2,
        "False": 2
    },

    "HTML": {
        "<!DOCTYPE html": 6,
        "<html": 5,
        "<head": 4,
        "<body": 4,
        "<div": 3,
        "</html>": 5,
        "</body>": 4
    }
}
#^^ dicionarios para guardar referencias das linguagens ^^
c

def analisar_codigo(codigo):
    pontos = {
        "C#": 0,
        "Java": 0,
        "Python": 0,
        "HTML": 0
    }

    for linguagem, referencias in referencias_linguagens.items():
        for referencia, peso in referencias.items():
            if referencia.lower() in codigo.lower():
                pontos[linguagem] += peso

    total = sum(pontos.values())

    porcentagens = {
        "C#": 0,
        "Java": 0,
        "Python": 0,
        "HTML": 0
    }

    if total > 0:
        for linguagem in pontos:
            porcentagens[linguagem] = round((pontos[linguagem] / total) * 100)

    return porcentagens, pontos
#^^ analisa o codigo digitado, percorrendo pelos dicionarios de referencia, faz a soma e da a porcentagem de quanto pode ser a linguagen ^^

st.set_page_config(
    page_title="Detector de Linguagem",
    page_icon="💻",
    layout="centered"
)

st.title("💻 Detector de Linguagem")
st.write("Cole um código e clique em **Analisar**.")

codigo_digitado = st.text_area(
    "Código:",
    height=280
)

porcentagens = {
    "C#": 0,
    "Java": 0,
    "Python": 0,
    "HTML": 0
}

pontos = {
    "C#": 0,
    "Java": 0,
    "Python": 0,
    "HTML": 0
}

if st.button("Analisar"):
    if codigo_digitado.strip() == "":
        st.warning("Digite algum código antes de analisar.")
    else:
        porcentagens, pontos = analisar_codigo(codigo_digitado)

        linguagem_detectada = max(porcentagens, key=porcentagens.get)

        if porcentagens[linguagem_detectada] == 0:
            st.error("Não consegui detectar a linguagem.")
        else:
            st.success(f"Linguagem detectada: **{linguagem_detectada}**")

st.subheader("Porcentagem por linguagem")

for linguagem, porcentagem in porcentagens.items():
    st.write(f"**{linguagem}**: {porcentagem}%")
    st.progress(porcentagem / 100)
#^^ interface do site/streamlit, configura, aplica titulo e caixa de texto explicando, cria a caixa de texto onde fica tudo armazenado ^^
#^^ recebe as porcentagens e pontos, botão para analisar, aviso caso não haja linguagem escrita, detector para analisar a linguagem pelos dicionarios ^^
#^^ vê quem tem mais porcentagem, mostra a linguagem detectada, titulo do resultado e resultado em si de cada linguagem e barra de progresso ^^
