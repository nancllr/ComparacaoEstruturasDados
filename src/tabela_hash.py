import re
import time
import tracemalloc
from pathlib import Path


class TabelaHash:
    def __init__(self, palavras=None, tamanho=600011):
        self.tamanho = tamanho
        self.tabela = [[] for _ in range(tamanho)]
        if palavras is not None:
            for palavra in palavras:
                indice = self._funcao_hash(palavra)
                self.tabela[indice].append(palavra)

    def _funcao_hash(self, palavra):
        return hash(palavra) % self.tamanho

    def buscar(self, palavra):
        indice = self._funcao_hash(palavra)
        return palavra in self.tabela[indice]


def executar_hash(palavras_dicionario, texto):
    palavras_consulta = list(dict.fromkeys(re.findall(
        r"[^\W\d_]+(?:[-'][^\W\d_]+)*", texto.casefold()
    )))

    tracemalloc.start()
    tabela = TabelaHash(palavras_dicionario)
    inicio = time.perf_counter()
    for palavra in palavras_consulta:
        tabela.buscar(palavra)
    tempo_busca = time.perf_counter() - inicio
    _, pico_memoria = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    caminho = Path(__file__).parent.parent / "test" / "testes.txt"
    with caminho.open("a", encoding="utf-8") as arquivo:
        arquivo.write("\n========== TABELA HASH ==========\n")
        arquivo.write(f"Tempo de busca: {tempo_busca:.6f} segundos\n")
        arquivo.write(f"Pico de memória: {pico_memoria / 1024:.2f} KB\n")
        arquivo.write("=================================\n")
