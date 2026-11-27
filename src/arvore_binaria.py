import re
import time
import tracemalloc
from pathlib import Path


class No:
    def __init__(self, palavra):
        self.palavra = palavra
        self.esquerda = None
        self.direita = None


class ArvoreBinariaBusca:
    def __init__(self, palavras=None):
        self.raiz = None
        if palavras is not None:
            for palavra in palavras:
                self.inserir(palavra)

    def inserir(self, palavra):
        novo_no = No(palavra)
        if self.raiz is None:
            self.raiz = novo_no
            return

        atual = self.raiz
        while True:
            if palavra < atual.palavra:
                if atual.esquerda is None:
                    atual.esquerda = novo_no
                    return
                atual = atual.esquerda
            elif palavra > atual.palavra:
                if atual.direita is None:
                    atual.direita = novo_no
                    return
                atual = atual.direita
            else:
                return

    def buscar(self, palavra):
        atual = self.raiz
        while atual is not None:
            if palavra == atual.palavra:
                return True
            if palavra < atual.palavra:
                atual = atual.esquerda
            else:
                atual = atual.direita
        return False


def executar_arvore(palavras_dicionario, texto):
    palavras_consulta = list(dict.fromkeys(re.findall(
        r"[^\W\d_]+(?:[-'][^\W\d_]+)*", texto.casefold()
    )))

    tracemalloc.start()
    arvore = ArvoreBinariaBusca(palavras_dicionario)
    inicio = time.perf_counter()
    for palavra in palavras_consulta:
        arvore.buscar(palavra)
    tempo_busca = time.perf_counter() - inicio
    _, pico_memoria = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    caminho = Path(__file__).parent.parent / "test" / "testes.txt"
    with caminho.open("a", encoding="utf-8") as arquivo:
        arquivo.write("\n========== ÁRVORE BINÁRIA DE BUSCA ==========\n")
        arquivo.write(f"Tempo de busca: {tempo_busca:.6f} segundos\n")
        arquivo.write(f"Pico de memória: {pico_memoria / 1024:.2f} KB\n")
        arquivo.write("=============================================\n")
