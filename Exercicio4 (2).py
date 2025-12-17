# Exercício 4
# Inserir chaves em uma árvore de busca binária vazia
# e imprimir a árvore após cada inserção


class BST:

    class Node:
        def __init__(self, chave):
            self.chave = chave
            self.esq = None
            self.dir = None

    def __init__(self):
        self.raiz = None

    def inserir(self, chave):
        self.raiz = self._inserir_rec(self.raiz, chave)

    def _inserir_rec(self, no, chave):
        if no is None:
            return self.Node(chave)

        if chave < no.chave:
            no.esq = self._inserir_rec(no.esq, chave)
        else:
            no.dir = self._inserir_rec(no.dir, chave)

        return no

    def imprimir(self, no=None, nivel=0):
        # imprime a árvore de lado
        if no is None:
            no = self.raiz

        if no is not None:
            self.imprimir(no.dir, nivel + 1)
            print("   " * nivel + str(no.chave))
            self.imprimir(no.esq, nivel + 1)

    def inorder(self):
        resultado = []
        self._inorder_rec(self.raiz, resultado)
        return resultado

    def _inorder_rec(self, no, resultado):
        if no is None:
            return
        self._inorder_rec(no.esq, resultado)
        resultado.append(no.chave)
        self._inorder_rec(no.dir, resultado)


def exercicio_4():
    print("\n" + "-" * 60)
    print("Exercício 4 - Inserção em Árvore de Busca Binária")
    print("-" * 60)

    chaves = [30, 40, 24, 58, 48, 26, 11, 13]
    arvore = BST()

    for i, chave in enumerate(chaves, 1):
        print(f"\nInserção {i}: {chave}")
        arvore.inserir(chave)
        print("Árvore após a inserção:")
        arvore.imprimir()
        print("Inorder:", arvore.inorder())
        print("-" * 40)


if __name__ == "__main__":
    exercicio_4()
