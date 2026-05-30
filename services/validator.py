"""
Módulo de validação para as operações SQL.

Este módulo fornece funções para validar se os dados fornecidos
são suficientes para gerar os comandos SQL solicitados.

Author: Sistema Gerador SQL
Version: 2.0
"""

from typing import List, Tuple
from models.table_model import Table
from models.join_model import Join

class Validator:
    """
    Classe responsável por validar as operações SQL.

    Esta classe contém métodos estáticos para verificar se uma operação
    pode ser executada com os dados fornecidos, retornando mensagens
    de erro claras quando algo está faltando.

    Example:
        >>> erros = Validator.validate_insert(tabela)
        >>> if erros:
        ...     print("Erros encontrados:", erros)
    """

    @staticmethod
    def validate_insert(table: Table) -> List[str]:
        """
        Valida se a operação INSERT pode ser executada.

        Verifica se a tabela tem nome, possui pelo menos uma coluna,
        e se todas as colunas têm a mesma quantidade de valores.

        Parameters:
            table (Table): Objeto Table com os dados para INSERT.

        Returns:
            List[str]: Lista de mensagens de erro. Lista vazia se for válido.

        Example:
            >>> erros = Validator.validate_insert(minha_tabela)
            >>> if not erros:
            ...     print("INSERT válido")
        """
        errors = []

        # Validação: Verificar se o nome da tabela foi informado
        if not table.name:
            errors.append("ERRO: O nome da tabela é obrigatório para INSERT")

        # Validação: Verificar se existe pelo menos uma coluna
        if not table.columns:
            errors.append("ERRO: É necessário pelo menos uma coluna para INSERT")

        # Validação: Verificar se todas as colunas têm nome
        for i, col in enumerate(table.columns):
            if not col.name:
                errors.append(f"ERRO: A coluna {i+1} não tem nome definido")

        # Validação: Verificar se todas as colunas têm a mesma quantidade de valores
        if table.columns:
            row_count = table.columns[0].get_row_count()
            for i, col in enumerate(table.columns):
                if col.get_row_count() != row_count:
                    errors.append(f"ERRO: A coluna '{col.name}' tem {col.get_row_count()} valores, mas deveria ter {row_count} valores (igual às outras colunas)")

        # Validação: Verificar se há pelo menos uma linha de dados
        if table.columns and table.columns[0].get_row_count() == 0:
            errors.append("ERRO: É necessário pelo menos uma linha de dados para INSERT")

        return errors

    @staticmethod
    def validate_update(table: Table, where_columns: List[str]) -> List[str]:
        """
        Valida se a operação UPDATE pode ser executada.

        Parameters:
            table (Table): Objeto Table com os dados para UPDATE.
            where_columns (List[str]): Lista de nomes de colunas que servem como condição WHERE.

        Returns:
            List[str]: Lista de mensagens de erro. Lista vazia se for válido.
        """
        errors = []

        if not table.name:
            errors.append("ERRO: O nome da tabela é obrigatório para UPDATE")

        if not table.columns:
            errors.append("ERRO: É necessário pelo menos uma coluna para atualizar no UPDATE")

        if not where_columns:
            errors.append("ERRO: É necessário pelo menos uma condição WHERE para UPDATE (segurança)")

        return errors

    @staticmethod
    def validate_select(table: Table, joins: List[Join]) -> List[str]:
        """
        Valida se a operação SELECT pode ser executada.

        Parameters:
            table (Table): Tabela principal da consulta.
            joins (List[Join]): Lista de JOINs a serem aplicados.

        Returns:
            List[str]: Lista de mensagens de erro. Lista vazia se for válido.
        """
        errors = []

        if not table.name:
            errors.append("ERRO: O nome da tabela principal é obrigatório para SELECT")

        for i, join in enumerate(joins):
            if not join.is_valid():
                errors.append(f"ERRO: JOIN {i+1} está incompleto - verifique tabela e colunas")

        return errors

    @staticmethod
    def validate_delete(table: Table, where_columns: List[str]) -> List[str]:
        """
        Valida se a operação DELETE pode ser executada.

        Parameters:
            table (Table): Objeto Table para DELETE.
            where_columns (List[str]): Lista de nomes de colunas que servem como condição WHERE.

        Returns:
            List[str]: Lista de mensagens de erro. Lista vazia se for válido.
        """
        errors = []

        if not table.name:
            errors.append("ERRO: O nome da tabela é obrigatório para DELETE")

        if not where_columns:
            errors.append("ERRO: É necessário pelo menos uma condição WHERE para DELETE (segurança)")

        return errors