from modelos.cardapio.item_cardapio import ItemCardapio
from modelos.avaliacao import Avaliacao


class Restaurante:
    restaurantes = []

    def __init__(self, nome, categoria):
        self.nome = nome.strip().title()
        self.categoria = categoria.upper()
        self.ativo = False
        self.cardapio = []
        self.avaliacao = []
        Restaurante.restaurantes.append(self)

    def alternar_estado(self):
        self.ativo = not self.ativo

    def __str__(self):
        return f'{self.nome} | {self.categoria}'

    @classmethod
    def buscar_por_nome(cls, nome):
        nome_busca = nome.strip().lower()

        for r in cls.restaurantes:
            if r.nome.lower() == nome_busca:
                return r
        return None

    @classmethod
    def listar_restaurantes(cls):
        cabecalho = (
            f"{'Nome do restaurante'.ljust(22)} | "
            f"{'Categoria'.ljust(20)} | "
            f"{'Avaliação'.ljust(10)} | "
            "Status"
        )

        print(cabecalho)

        for i in cls.restaurantes:
            status = 'ativado' if i.ativo else 'desativado'

            print(
                f'{i.nome.ljust(22)} | '
                f'{i.categoria.ljust(20)} | '
                f'{str(i.media_avaliacao).ljust(10)} | '
                f'{status}'
            )

    def receber_avaliacao(self, cliente, nota):
        if nota >= 1 and nota <= 5:
            avaliacao = Avaliacao(cliente, nota)
            self.avaliacao.append(avaliacao)

    @property
    def media_avaliacao(self):
        if not self.avaliacao:
            return 0.0

        soma_das_notas = 0

        for i in self.avaliacao:
            soma_das_notas += i.nota

        quantidade_de_notas = len(self.avaliacao)

        media = soma_das_notas / quantidade_de_notas

        return round(media, 1)

    def adicionar_no_cardapio(self, item):
        if isinstance(item, ItemCardapio):
            self.cardapio.append(item)

    def exibir_cardapio(self):
        print(f'\nCardapio do restaurante {self.nome}\n')

        if not self.cardapio:
            print('Nenhum item cadastrado no cardapio.')
        else:
            for i, item in enumerate(self.cardapio, start=1):

                if hasattr(item, 'descricao'):
                    print(
                        f'{i}. Nome: {item.nome} | '
                        f'Preço: R${item.preco:.2f} | '
                        f'Descrição: {item.descricao}'
                    )
                else:
                    print(
                        f'{i}. Nome: {item.nome} | '
                        f'Preço: R${item.preco:.2f} | '
                        f'Tamanho: {item.tamanho}'
                    )