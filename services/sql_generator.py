"""
Módulo principal para geração de comandos SQL.

Este módulo contém a classe SQLGenerator que é responsável por
transformar os objetos Table, Column e Join em comandos SQL válidos.

Author: Sistema Gerador SQL
Version: 2.0
"""

from typing import List
from models.table_model import Table
from models.column_model import Column
from models.join_model import Join

class SQLGenerator:
    """
    Classe responsável por gerar comandos SQL a partir de objetos Table.

    Esta classe contém métodos para gerar os diferentes tipos de comandos
    SQL: INSERT, UPDATE, SELECT, DELETE.

    Example:
        >>> generator = SQLGenerator()
        >>> sql = generator.generate_insert(minha_tabela)
        >>> print(sql)
    """

    def __init__(self):
        """
        Construtor da classe SQLGenerator.

        Inicializa o gerador de SQL com configurações padrão.
        """
        pass

    def generate_insert(self, table: Table) -> str:
        """
        Gera um comando INSERT com múltiplas linhas em um único VALUES.

        Este método constrói um INSERT SQL no formato:
        INSERT INTO schema.tabela (coluna1, coluna2) VALUES
        ('valor1_linha1', 'valor2_linha1'),
        ('valor1_linha2', 'valor2_linha2');

        Parameters:
            table (Table): Objeto Table contendo nome da tabela e colunas.

        Returns:
            str: Comando SQL INSERT completo com múltiplas linhas.

        Example:
            >>> tabela = Table("public", "usuarios")
            >>> col1 = Column("nome")
            >>> col1.add_value("João")
            >>> col1.add_value("Maria")
            >>> col2 = Column("idade")
            >>> col2.add_value("30")
            >>> col2.add_value("25")
            >>> tabela.add_column(col1)
            >>> tabela.add_column(col2)
            >>> generator.generate_insert(tabela)
            "INSERT INTO public.usuarios (nome, idade) VALUES ('João', '30'), ('Maria', '25');"
        """
        # Extrai os nomes das colunas
        column_names = [col.name for col in table.columns]

        # Verifica quantas linhas serão inseridas
        if not table.columns:
            return "-- ERRO: Nenhuma coluna definida"

        row_count = table.columns[0].get_row_count()

        # Constrói os VALUES para cada linha
        all_values = []

        for row_idx in range(row_count):
            row_values = []
            for col in table.columns:
                # Pega o valor da coluna para esta linha específica
                value = col.get_value(row_idx)
                # Escapa aspas simples para evitar erro SQL
                value = value.replace("'", "''")
                row_values.append(f"'{value}'")

            all_values.append(f"({', '.join(row_values)})")

        # Constrói o INSERT completo
        full_table_name = table.get_full_name()
        columns_str = ", ".join(column_names)
        values_str = ",\n    ".join(all_values)

        sql = f"INSERT INTO {full_table_name} ({columns_str}) VALUES \n    {values_str};"

        return sql

    def generate_update(self, table: Table, where_columns: List[str]) -> str:
        """
        Gera um comando UPDATE.

        Parameters:
            table (Table): Objeto Table com as colunas a serem atualizadas.
            where_columns (List[str]): Nomes das colunas usadas na condição WHERE.

        Returns:
            str: Comando SQL UPDATE completo.
        """
        set_clauses = []
        for col in table.columns:
            # Para UPDATE, usamos o primeiro valor (índice 0)
            value = col.get_value(0) if col.get_row_count() > 0 else ""
            value = value.replace("'", "''")
            set_clauses.append(f"{col.name} = '{value}'")

        set_str = ", ".join(set_clauses)

        where_clauses = []
        for col_name in where_columns:
            column = table.get_column(col_name)
            if column:
                value = column.get_value(0) if column.get_row_count() > 0 else ""
                value = value.replace("'", "''")
                where_clauses.append(f"{col_name} = '{value}'")

        where_str = " AND ".join(where_clauses)

        full_table_name = table.get_full_name()
        sql = f"UPDATE {full_table_name} SET {set_str} WHERE {where_str};"

        return sql

    def generate_select(self, table: Table, columns_to_select: List[str],
                        where_columns: List[str], joins: List[Join]) -> str:
        """
        Gera um comando SELECT com suporte a JOINs.

        Parameters:
            table (Table): Tabela principal da consulta.
            columns_to_select (List[str]): Nomes das colunas a serem selecionadas.
            where_columns (List[str]): Nomes das colunas usadas na condição WHERE.
            joins (List[Join]): Lista de JOINs a serem aplicados.

        Returns:
            str: Comando SQL SELECT completo.
        """
        if not columns_to_select or columns_to_select[0] == '*':
            select_clause = "*"
        else:
            select_clause = ", ".join(columns_to_select)

        full_table_name = table.get_full_name()
        sql = f"SELECT {select_clause} FROM {full_table_name}"

        for join in joins:
            if join.is_valid():
                join_table_name = join.join_table.get_full_name()
                sql += f" {join.join_type} JOIN {join_table_name} ON {join.main_column} = {join.join_column}"

        if where_columns:
            where_clauses = []
            for col_name in where_columns:
                column = table.get_column(col_name)
                if column:
                    value = column.get_value(0) if column.get_row_count() > 0 else ""
                    value = value.replace("'", "''")
                    where_clauses.append(f"{col_name} = '{value}'")

            if where_clauses:
                where_str = " AND ".join(where_clauses)
                sql += f" WHERE {where_str}"

        sql += ";"
        return sql

    def generate_delete(self, table: Table, where_columns: List[str]) -> str:
        """
        Gera um comando DELETE.

        Parameters:
            table (Table): Objeto Table com os dados para DELETE.
            where_columns (List[str]): Nomes das colunas usadas na condição WHERE.

        Returns:
            str: Comando SQL DELETE completo.
        """
        where_clauses = []
        for col_name in where_columns:
            column = table.get_column(col_name)
            if column:
                value = column.get_value(0) if column.get_row_count() > 0 else ""
                value = value.replace("'", "''")
                where_clauses.append(f"{col_name} = '{value}'")

        where_str = " AND ".join(where_clauses)

        full_table_name = table.get_full_name()
        sql = f"DELETE FROM {full_table_name} WHERE {where_str};"

        return sql