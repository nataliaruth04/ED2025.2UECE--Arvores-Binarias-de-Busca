# Exercício 3
# Implementação de uma árvore rubro-negra (RedBlackTreeMap)

VERMELHO = True
PRETO = False


class RedBlackTreeMap:

    class Node:
        def __init__(self, chave, valor, cor=VERMELHO):
            self.chave = chave
            self.valor = valor
            self.cor = cor
            self.esq = None
            self.dir = None

    def __init__(self):
        self.raiz = None

    def _eh_vermelho(self, no):
        return no is not None and no.cor == VERMELHO

    def _rotacao_esquerda(self, h):
        x = h.dir
        h.dir = x.esq
        x.esq = h
        x.cor = h.cor
        h.cor = VERMELHO
        return x

    def _rotacao_direita(self, h):
        x = h.esq
        h.esq = x.dir
        x.dir = h
        x.cor = h.cor
        h.cor = VERMELHO
        return x

    def _troca_cores(self, h):
        h.cor = VERMELHO
        h.esq.cor = PRETO
        h.dir.cor = PRETO

    def inserir(self, chave, valor):
        self.raiz = self._inserir_rec(self.raiz, chave, valor)
        self.raiz.cor = PRETO

    def _inserir_rec(self, h, chave, valor):
        if h is None:
            return self.Node(chave, valor)

        if chave < h.chave:
            h.esq = self._inserir_rec(h.esq, chave, valor)
        elif chave > h.chave:
            h.dir = self._inserir_rec(h.dir, chave, valor)
        else:
            h.valor = valor

        # corrige possíveis violações das propriedades
        if self._eh_vermelho(h.dir) and not self._eh_vermelho(h.esq):
            h = self._rotacao_esquerda(h)

        if self._eh_vermelho(h.esq) and self._eh_vermelho(h.esq.esq):
            h = self._rotacao_direita(h)

        if self._eh_vermelho(h.esq) and self._eh_vermelho(h.dir):
            self._troca_cores(h)

        return h

    def imprimir(self, no=None, nivel=0):
        # impressão da árvore com cores
        if no is None:
            no = self.raiz

        if no is not None:
            self.imprimir(no.dir, nivel + 1)
            cor = "R" if no.cor == VERMELHO else "B"
            print("   " * nivel + f"{no.chave}({cor})")
            self.imprimir(no.esq, nivel + 1)


if __name__ == "__main__":
    arvore = RedBlackTreeMap()

    valores = [5, 16, 22, 45, 2, 10, 18, 30, 50, 12, 1]
    for v in valores:
        arvore.inserir(v, v)

    print("Árvore Rubro-Negra:")
    arvore.imprimir()
