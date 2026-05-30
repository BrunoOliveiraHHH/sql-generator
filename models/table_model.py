"""
Módulo que define a estrutura de uma tabela de banco de dados.

Classe responsável por representar uma tabela no banco de dados,
incluindo seu nome e suas colunas.

Author: Sistema Gerador SQL
Version: 1.0
"""

from typing import List, Optional
from models.column_model import Column


class Table:
    """
    Classe que representa uma tabela no banco de dados.

    Esta classe armazena informações sobre uma tabela, como seu nome
    e as colunas que a compõem. É utilizada como base para gerar
    comandos SQL como INSERT, UPDATE, SELECT e DELETE.

    Attributes:
        schema (str): Nome do schema ou domínio da tabela. Pode ser vazio.
        name (str): Nome da tabela.
        columns (List[Column]): Lista de colunas da tabela.

    Example:
        >>> tabela = Table("public", "usuarios")
        >>> tabela.add_column(Column("nome", "João"))
        >>> tabela.add_column(Column("idade", "30"))
    """

    def __init__(self, schema: str = "", name: str = ""):
        """
        Construtor da classe Table.

        Parameters:
            schema (str): Nome do schema/domínio. Padrão é string vazia.
            name (str): Nome da tabela. Padrão é string vazia.

        Returns:
            None: Este construtor não retorna valor.

        Example:
            >>> tabela = Table("dbo", "produtos")
        """
        self.schema = schema
        self.name = name
        self.columns: List[Column] = []

    def add_column(self, column: Column) -> None:
        """
        Adiciona uma nova coluna à tabela.

        Parameters:
            column (Column): Objeto Column a ser adicionado.

        Returns:
            None: Este método não retorna valor.

        Example:
            >>> tabela = Table("public", "clientes")
            >>> coluna = Column("email", "cliente@email.com")
            >>> tabela.add_column(coluna)
        """
        self.columns.append(column)

    def remove_column(self, column_name: str) -> bool:
        """
        Remove uma coluna da tabela pelo nome.

        Parameters:
            column_name (str): Nome da coluna a ser removida.

        Returns:
            bool: True se a coluna foi encontrada e removida, False caso contrário.

        Example:
            >>> tabela.remove_column("telefone_antigo")
            True
        """
        for i, col in enumerate(self.columns):
            if col.name == column_name:
                self.columns.pop(i)
                return True
        return False

    def get_column(self, column_name: str) -> Optional[Column]:
        """
        Busca uma coluna pelo nome.

        Parameters:
            column_name (str): Nome da coluna a ser buscada.

        Returns:
            Optional[Column]: A coluna encontrada ou None se não existir.

        Example:
            >>> coluna = tabela.get_column("email")
            >>> if coluna:
            ...     print(coluna.value)
        """
        for col in self.columns:
            if col.name == column_name:
                return col
        return None

    def get_full_name(self) -> str:
        """
        Retorna o nome completo da tabela incluindo o schema.

        Se o schema estiver presente, retorna "schema.tabela".
        Se não houver schema, retorna apenas o nome da tabela.

        Parameters:
            self: Referência ao próprio objeto.

        Returns:
            str: Nome completo da tabela.

        Example:
            >>> tabela = Table("vendas", "pedidos")
            >>> tabela.get_full_name()
            'vendas.pedidos'
            >>> tabela2 = Table("", "clientes")
            >>> tabela2.get_full_name()
            'clientes'
        """
        if self.schema and self.schema.strip():
            return f"{self.schema}.{self.name}"
        return self.name

    def to_dict(self) -> dict:
        """
        Converte o objeto Table para um dicionário.

        Este método serializa a tabela e todas as suas colunas
        para um formato que pode ser convertido para JSON.

        Parameters:
            self: Referência ao próprio objeto.

        Returns:
            dict: Dicionário com schema, nome e lista de colunas.

        Example:
            >>> tabela = Table("public", "usuarios")
            >>> tabela.to_dict()
            {'schema': 'public', 'name': 'usuarios', 'columns': []}
        """
        return {
            'schema': self.schema,
            'name': self.name,
            'columns': [col.to_dict() for col in self.columns]
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Table':
        """
        Cria um objeto Table a partir de um dicionário.

        Método de classe que reconstrói uma Table a partir de dados
        recebidos pela API, incluindo a recriação das colunas.

        Parameters:
            data (dict): Dicionário com schema, name e columns.

        Returns:
            Table: Nova instância de Table com os dados fornecidos.

        Example:
            >>> dados = {
            ...     'schema': 'public',
            ...     'name': 'produtos',
            ...     'columns': [{'name': 'id', 'value': '1'}]
            ... }
            >>> tabela = Table.from_dict(dados)
        """
        table = cls(
            schema=data.get('schema', ''),
            name=data.get('name', '')
        )

        for col_data in data.get('columns', []):
            column = Column.from_dict(col_data)
            table.add_column(column)

        return table