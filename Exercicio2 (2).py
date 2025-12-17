# Exercício 2
# Implementação de uma árvore AVL


class AVLTreeMap:

    class Node:
        def __init__(self, chave, valor):
            self.chave = chave
            self.valor = valor
            self.esq = None
            self.dir = None
            self.altura = 1

    def __init__(self):
        self.raiz = None

    def _altura(self, no):
        if no is None:
            return 0
        return no.altura

    def _fator_balanceamento(self, no):
        return self._altura(no.esq) - self._altura(no.dir)

    def _rotacao_direita(self, y):
        x = y.esq
        t2 = x.dir

        x.dir = y
        y.esq = t2

        y.altura = 1 + max(self._altura(y.esq), self._altura(y.dir))
        x.altura = 1 + max(self._altura(x.esq), self._altura(x.dir))

        return x

    def _rotacao_esquerda(self, x):
        y = x.dir
        t2 = y.esq

        y.esq = x
        x.dir = t2

        x.altura = 1 + max(self._altura(x.esq), self._altura(x.dir))
        y.altura = 1 + max(self._altura(y.esq), self._altura(y.dir))

        return y

    def inserir(self, chave, valor):
        self.raiz = self._inserir_rec(self.raiz, chave, valor)

    def _inserir_rec(self, no, chave, valor):
        # inserção normal de BST
        if no is None:
            return self.Node(chave, valor)

        if chave < no.chave:
            no.esq = self._inserir_rec(no.esq, chave, valor)
        elif chave > no.chave:
            no.dir = self._inserir_rec(no.dir, chave, valor)
        else:
            no.valor = valor
            return no

        # atualiza a altura
        no.altura = 1 + max(self._altura(no.esq), self._altura(no.dir))

        balance = self._fator_balanceamento(no)

        # casos de rotação
        if balance > 1 and chave < no.esq.chave:
            return self._rotacao_direita(no)

        if balance < -1 and chave > no.dir.chave:
            return self._rotacao_esquerda(no)

        if balance > 1 and chave > no.esq.chave:
            no.esq = self._rotacao_esquerda(no.esq)
            return self._rotacao_direita(no)

        if balance < -1 and chave < no.dir.chave:
            no.dir = self._rotacao_direita(no.dir)
            return self._rotacao_esquerda(no)

        return no

    def imprimir(self, no=None, nivel=0):
        # imprime a árvore de lado
        if no is None:
            no = self.raiz

        if no is not None:
            self.imprimir(no.dir, nivel + 1)
            print("   " * nivel + str(no.chave))
            self.imprimir(no.esq, nivel + 1)


if __name__ == "__main__":
    arvore = AVLTreeMap()

    valores = [30, 40, 24, 58, 48, 26, 11, 13]
    for v in valores:
        arvore.inserir(v, v)

    print("Árvore AVL:")
    arvore.imprimir()
