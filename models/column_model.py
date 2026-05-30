"""
Módulo que define a estrutura de uma coluna de banco de dados.

Classe responsável por representar uma coluna em uma tabela,
armazenando seu nome e os valores associados para múltiplas linhas.

Author: Sistema Gerador SQL
Version: 2.0
"""

from typing import List, Any

class Column:
    """
    Classe que representa uma coluna em uma tabela de banco de dados.

    Esta classe é utilizada para armazenar informações sobre uma coluna
    específica, incluindo seu nome e os valores que serão utilizados em
    operações de INSERT com múltiplas linhas.

    Attributes:
        name (str): Nome da coluna no banco de dados.
        values (List[str]): Lista de valores para múltiplas linhas.

    Example:
        >>> coluna = Column("nome_usuario")
        >>> coluna.add_value("João Silva")
        >>> coluna.add_value("Maria Santos")
        >>> print(coluna.values)
        ['João Silva', 'Maria Santos']
    """

    def __init__(self, name: str = ""):
        """
        Construtor da classe Column.

        Parameters:
            name (str): Nome da coluna. Padrão é string vazia.

        Returns:
            None: Este construtor não retorna valor.

        Example:
            >>> coluna = Column("idade")
        """
        self.name = name
        self.values: List[str] = []

    def add_value(self, value: str) -> None:
        """
        Adiciona um valor à lista de valores da coluna.

        Parameters:
            value (str): Valor a ser adicionado.

        Returns:
            None: Este método não retorna valor.

        Example:
            >>> coluna = Column("telefone")
            >>> coluna.add_value("11999999999")
            >>> coluna.add_value("11888888888")
        """
        self.values.append(value)

    def remove_value(self, index: int) -> bool:
        """
        Remove um valor da lista pelo índice.

        Parameters:
            index (int): Índice do valor a ser removido.

        Returns:
            bool: True se removido com sucesso, False caso contrário.

        Example:
            >>> coluna.remove_value(0)
            True
        """
        if 0 <= index < len(self.values):
            self.values.pop(index)
            return True
        return False

    def get_value(self, index: int) -> str:
        """
        Retorna um valor específico pelo índice.

        Parameters:
            index (int): Índice do valor desejado.

        Returns:
            str: Valor na posição especificada.

        Example:
            >>> valor = coluna.get_value(0)
        """
        if 0 <= index < len(self.values):
            return self.values[index]
        return ""

    def get_row_count(self) -> int:
        """
        Retorna o número de linhas/valores nesta coluna.

        Returns:
            int: Quantidade de valores armazenados.

        Example:
            >>> total = coluna.get_row_count()
        """
        return len(self.values)

    def to_dict(self) -> dict:
        """
        Converte o objeto Column para um dicionário.

        Returns:
            dict: Dicionário com nome e lista de valores.

        Example:
            >>> coluna.to_dict()
            {'name': 'email', 'values': ['a@b.com', 'c@d.com']}
        """
        return {
            'name': self.name,
            'values': self.values
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Column':
        """
        Cria um objeto Column a partir de um dicionário.

        Parameters:
            data (dict): Dicionário com 'name' e 'values'.

        Returns:
            Column: Nova instância de Column.

        Example:
            >>> dados = {'name': 'produto', 'values': ['Notebook', 'Mouse']}
            >>> coluna = Column.from_dict(dados)
        """
        column = cls(name=data.get('name', ''))
        column.values = data.get('values', [])
        return column