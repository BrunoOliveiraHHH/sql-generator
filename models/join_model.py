"""
Módulo que define a estrutura de JOIN entre tabelas.

Classe responsável por representar uma relação de JOIN entre duas tabelas,
especificando como elas devem ser conectadas em uma consulta SELECT.

Author: Sistema Gerador SQL
Version: 1.0
"""

from typing import Optional
from models.table_model import Table


class Join:
    """
    Classe que representa uma operação de JOIN entre duas tabelas.

    Esta classe armazena as informações necessárias para criar um JOIN
    em SQL, incluindo a tabela a ser joineda, a coluna da tabela principal,
    a coluna da tabela joineda e o tipo de JOIN.

    Attributes:
        join_table (Table): Tabela que será joineda (ex: INNER JOIN tabela).
        main_column (str): Coluna da tabela principal para a condição.
        join_column (str): Coluna da tabela joineda para a condição.
        join_type (str): Tipo de JOIN (INNER, LEFT, RIGHT, FULL).

    Example:
        >>> tabela_pedidos = Table("vendas", "pedidos")
        >>> tabela_clientes = Table("vendas", "clientes")
        >>> join = Join(tabela_clientes, "cliente_id", "id", "INNER")
    """

    # Constantes para os tipos de JOIN (como constantes estáticas em Java)
    INNER_JOIN = "INNER"
    LEFT_JOIN = "LEFT"
    RIGHT_JOIN = "RIGHT"
    FULL_JOIN = "FULL"

    # Lista de tipos válidos
    VALID_JOIN_TYPES = [INNER_JOIN, LEFT_JOIN, RIGHT_JOIN, FULL_JOIN]

    def __init__(self, join_table: Optional[Table] = None,
                 main_column: str = "",
                 join_column: str = "",
                 join_type: str = INNER_JOIN):
        """
        Construtor da classe Join.

        Parameters:
            join_table (Optional[Table]): Tabela a ser joineda.
            main_column (str): Coluna da tabela principal para a condição.
            join_column (str): Coluna da tabela joineda para a condição.
            join_type (str): Tipo de JOIN. Padrão é INNER.

        Returns:
            None: Este construtor não retorna valor.

        Example:
            >>> join = Join(tabela, "pedido_id", "id", "LEFT")
        """
        self.join_table = join_table
        self.main_column = main_column
        self.join_column = join_column
        self.join_type = join_type if join_type in self.VALID_JOIN_TYPES else self.INNER_JOIN

    def is_valid(self) -> bool:
        """
        Verifica se o JOIN está configurado corretamente.

        Parameters:
            self: Referência ao próprio objeto.

        Returns:
            bool: True se todas as propriedades necessárias estão preenchidas.

        Example:
            >>> if join.is_valid():
            ...     print("JOIN válido")
        """
        return (self.join_table is not None and
                self.join_table.name and
                self.main_column and
                self.join_column)

    def to_dict(self) -> dict:
        """
        Converte o objeto Join para um dicionário.

        Parameters:
            self: Referência ao próprio objeto.

        Returns:
            dict: Dicionário com todas as propriedades do JOIN.

        Example:
            >>> join.to_dict()
            {'main_column': 'cliente_id', 'join_column': 'id', 'join_type': 'INNER'}
        """
        return {
            'main_column': self.main_column,
            'join_column': self.join_column,
            'join_type': self.join_type
        }