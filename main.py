import requests
from bs4 import BeautifulSoup

url = "https://g1.globo.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

# remove scripts e estilos
for script in soup(["script", "style"]):
    script.extract()

texto = soup.get_text()

# limpa espaços
linhas = [linha.strip() for linha in texto.splitlines()]
texto_limpo = "\n".join([linha for linha in linhas if linha])

# limita tamanho (importante)
texto_limpo = texto_limpo[:2000]


def resumir_texto(texto):
    try:
        resposta = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": f"Resuma o texto abaixo de forma simples e fácil para idosos entenderem:\n\n{texto}"
            }
        )

        return resposta.json().get("response", "Erro ao gerar resumo.")

    except Exception as e:
        return f"Erro: {e}"


resumo = resumir_texto(texto_limpo)

print("\n--- RESUMO ---\n")
print(resumo)