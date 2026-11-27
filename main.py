from pathlib import Path

from src.arvore_binaria import executar_arvore
from src.tabela_hash import executar_hash
from src.vetor_ordenado import executar_vetor


def carregar_dicionario():
    caminho_dic = Path(__file__).parent / "dicionario.txt"
    with caminho_dic.open("r", encoding="utf-8") as arquivo:
        return list(set(
            linha.strip().casefold()
            for linha in arquivo
            if linha.strip()
        ))


def main():
    pasta_base = Path(__file__).parent
    pasta_test = pasta_base / "test"
    pasta_test.mkdir(parents=True, exist_ok=True)

    testes = [
        ("texto_300k_palavras_comuns.txt", "teste_palavras_repetidas.txt"),
        ("texto_300k_palavras_unicas.txt", "teste_palavras_unicas.txt"),
    ]

    palavras = carregar_dicionario()

    for arquivo_txt, nome_relatorio in testes:
        print(f"Executando buscas para: {arquivo_txt}...")
        texto = (pasta_base / arquivo_txt).read_text(encoding="utf-8")
        caminho_relatorio = pasta_test / "testes.txt"
        caminho_relatorio.write_text(
            f"Arquivo analisado: {arquivo_txt}\n",
            encoding="utf-8"
        )

        executar_arvore(palavras, texto)
        executar_hash(palavras, texto)
        executar_vetor(palavras, texto)

        caminho_relatorio.replace(pasta_test / nome_relatorio)

    print("\nConcluído! Relatórios salvos na pasta 'test'.")


if __name__ == "__main__":
    main()
