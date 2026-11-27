import re
import time
import tracemalloc
from pathlib import Path
from bisect import bisect_left


class VetorOrdenado:
    def __init__(self, palavras=None):
        self.vetor = sorted(set(palavras or []))

    def buscar(self, palavra):
        indice = bisect_left(self.vetor, palavra)
        return indice < len(self.vetor) and self.vetor[indice] == palavra


def executar_vetor(palavras_dicionario, texto):
    palavras_consulta = list(dict.fromkeys(re.findall(
        r"[^\W\d_]+(?:[-'][^\W\d_]+)*", texto.casefold()
    )))

    tracemalloc.start()
    vetor = VetorOrdenado(palavras_dicionario)
    inicio = time.perf_counter()
    for palavra in palavras_consulta:
        vetor.buscar(palavra)
    tempo_busca = time.perf_counter() - inicio
    _, pico_memoria = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    caminho = Path(__file__).parent.parent / "test" / "testes.txt"
    with caminho.open("a", encoding="utf-8") as arquivo:
        arquivo.write("\n========== VETOR ORDENADO ==========\n")
        arquivo.write(f"Tempo de busca: {tempo_busca:.6f} segundos\n")
        arquivo.write(f"Pico de memória: {pico_memoria / 1024:.2f} KB\n")
        arquivo.write("====================================\n")
