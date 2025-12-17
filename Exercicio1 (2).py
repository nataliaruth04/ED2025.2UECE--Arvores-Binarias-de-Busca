# Exercício 1
# Implementação de uma árvore binária de busca (TreeMap)


class BSTMap:

    class Node:
        def __init__(self, chave, valor):
            self.chave = chave
            self.valor = valor
            self.esq = None
            self.dir = None

    def __init__(self):
        self.raiz = None

    def inserir(self, chave, valor):
        self.raiz = self._inserir_rec(self.raiz, chave, valor)

    def _inserir_rec(self, no, chave, valor):
        # se chegou em uma posição vazia, cria o nó
        if no is None:
            return self.Node(chave, valor)

        # vai para a subárvore esquerda
        if chave < no.chave:
            no.esq = self._inserir_rec(no.esq, chave, valor)

        # vai para a subárvore direita
        elif chave > no.chave:
            no.dir = self._inserir_rec(no.dir, chave, valor)

        # se a chave já existe, apenas atualiza o valor
        else:
            no.valor = valor

        return no

    def buscar(self, chave):
        atual = self.raiz

        # busca iterativa
        while atual is not None:
            if chave == atual.chave:
                return atual.valor
            elif chave < atual.chave:
                atual = atual.esq
            else:
                atual = atual.dir

        return None

    def imprimir(self, no=None, nivel=0):
        # impressão da árvore de lado
        if no is None:
            no = self.raiz

        if no is not None:
            self.imprimir(no.dir, nivel + 1)
            print("   " * nivel + str(no.chave))
            self.imprimir(no.esq, nivel + 1)


if __name__ == "__main__":
    arvore = BSTMap()

    valores = [30, 40, 24, 58, 48, 26, 11, 13]
    for v in valores:
        arvore.inserir(v, v)

    print("Árvore binária de busca:")
    arvore.imprimir()

    print("\nBusca:")
    print("Buscar 26:", arvore.buscar(26))
    print("Buscar 100:", arvore.buscar(100))
