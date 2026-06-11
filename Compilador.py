import streamlit as st

referencias_linguagens = {
    "C#": {
        "using System": 6,
        "Console.WriteLine": 7,
        "namespace ": 5,
        "static void Main": 6,
        "string[] args": 4,
        "public class": 3,
        "private ": 2,
        "new List<": 4,
        "GetComponent<": 5,
        "MonoBehaviour": 6
    },

    "Java": {
        "public static void main": 7,
        "System.out.println": 7,
        "String[] args": 5,
        "import java.": 6,
        "Scanner ": 4,
        "ArrayList<>": 4,
        "extends ": 3,
        "implements ": 3,
        "new Scanner": 5
    },

    "Python": {
        "def ": 6,
        "print()": 5,
        "import ": 2,
        "from ": 2,
        "elif": 4,
        "self": 4,
        "None": 5,
        "True": 3,
        "False": 3,
        "__init__": 6,
        "range()": 4
    },

    "HTML": {
        "<!DOCTYPE html>": 8,
        "<html>": 7,
        "<head>": 5,
        "<body>": 5,
        "<div>": 4,
        "<p>": 3,
        "<h1>": 4,
        "</html>": 7,
        "</body>": 6
    },

    "JavaScript": {
        "function ": 6,
        "console.log": 7,
        "let ": 5,
        "const ": 5,
        "var ": 4,
        "document.querySelector": 7,
        "document.getElementById": 7,
        "addEventListener": 6,
        "=>": 5,
        "JSON.stringify": 5
    },

    "CSS": {
        "background-color": 7,
        "font-size": 6,
        "color:": 4,
        "margin:": 5,
        "padding:": 5,
        "display: flex": 7,
        "justify-content": 6,
        "align-items": 6,
        "border-radius": 6,
        "@media": 7
    },

    "PHP": {
        "<?php": 9,
        "echo ": 6,
        "$_POST": 7,
        "$_GET": 7,
        "$_SESSION": 7,
        "include ": 5,
        "require ": 5,
        "function ": 3,
        "->": 5,
        "mysqli_connect": 7
    }
}
#^^ dicionarios para guardar referencias das linguagens ^^

def analisar_codigo(codigo):
    pontos = {
        "C#": 0,
        "Java": 0,
        "Python": 0,
        "HTML": 0,
        "JavaScript": 0,
        "CSS": 0,
        "PHP": 0
    }

    codigo_minusculo = codigo.lower()

    for linguagem, referencias in referencias_linguagens.items():
        for referencia, peso in referencias.items():
            if referencia.lower() in codigo_minusculo:
                pontos[linguagem] += peso

    total = sum(pontos.values())

    porcentagens = {
        "C#": 0,
        "Java": 0,
        "Python": 0,
        "HTML": 0,
        "JavaScript": 0,
        "CSS": 0,
        "PHP": 0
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
    "HTML": 0,
    "JavaScript": 0,
    "CSS": 0,
    "PHP": 0
}

pontos = {
    "C#": 0,
    "Java": 0,
    "Python": 0,
    "HTML": 0,
    "JavaScript": 0,
    "CSS": 0,
    "PHP": 0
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
