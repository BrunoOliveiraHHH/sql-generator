"""
Aplicação principal do Gerador de Scripts SQL.

Esta é a API principal que fornece endpoints REST para gerar scripts SQL
através de uma interface web. Utiliza Flask para criar o servidor web.

Author: Sistema Gerador SQL
Version: 1.0
"""

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from models.table_model import Table
from models.column_model import Column
from models.join_model import Join
from services.sql_generator import SQLGenerator
from services.validator import Validator

# Cria a aplicação Flask
app = Flask(__name__)
CORS(app)  # Permite requisições de diferentes origens

# Instancia o gerador de SQL (singleton pattern)
sql_generator = SQLGenerator()

@app.route('/')
def index():
    """
    Rota principal que renderiza a página inicial.

    Returns:
        str: HTML da página inicial renderizada.

    Example:
        GET / -> Retorna a página index.html
    """
    return render_template('index.html')


@app.route('/api/generate/insert', methods=['POST'])
def generate_insert():
    """
    Endpoint para gerar script INSERT com múltiplas linhas.

    Espera receber um JSON com:
    {
        "schema": "nome_do_schema",
        "table": "nome_da_tabela",
        "columns": [
            {
                "name": "coluna1",
                "values": ["valor1_linha1", "valor1_linha2", "valor1_linha3"]
            },
            {
                "name": "coluna2",
                "values": ["valor2_linha1", "valor2_linha2", "valor2_linha3"]
            }
        ]
    }

    Returns:
        JSON: Contém o SQL gerado ou lista de erros.

    Example:
        POST /api/generate/insert
        Body: {
            "schema": "public",
            "table": "usuarios",
            "columns": [
                {"name": "nome", "values": ["João", "Maria", "Carlos"]},
                {"name": "email", "values": ["joao@email.com", "maria@email.com", "carlos@email.com"]}
            ]
        }
    """
    try:
        data = request.get_json()

        # Cria o objeto Table
        table = Table(
            schema=data.get('schema', ''),
            name=data.get('table', '')
        )

        # Adiciona as colunas com seus múltiplos valores
        for col_data in data.get('columns', []):
            column = Column(name=col_data.get('name', ''))
            # Adiciona todos os valores para esta coluna
            for value in col_data.get('values', []):
                column.add_value(str(value))
            table.add_column(column)

        # Valida os dados
        errors = Validator.validate_insert(table)

        if errors:
            return jsonify({
                'success': False,
                'errors': errors,
                'sql': None
            }), 400

        # Gera o SQL
        sql = sql_generator.generate_insert(table)

        return jsonify({
            'success': True,
            'errors': [],
            'sql': sql
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'errors': [f"Erro inesperado: {str(e)}"],
            'sql': None
        }), 500


@app.route('/api/generate/update', methods=['POST'])
def generate_update():
    """
    Endpoint para gerar script UPDATE.

    Espera receber um JSON com:
    {
        "schema": "nome_do_schema",
        "table": "nome_da_tabela",
        "columns": [
            {"name": "coluna1", "value": "valor1"}
        ],
        "where_columns": ["id"]
    }

    Returns:
        JSON: Contém o SQL gerado ou lista de erros.
    """
    try:
        data = request.get_json()

        # Cria o objeto Table
        table = Table(
            schema=data.get('schema', ''),
            name=data.get('table', '')
        )

        # Adiciona as colunas (incluindo as do WHERE)
        for col_data in data.get('columns', []):
            column = Column(
                name=col_data.get('name', ''),
                value=col_data.get('value', '')
            )
            table.add_column(column)

        # Obtém as colunas para o WHERE
        where_columns = data.get('where_columns', [])

        # Valida os dados
        errors = Validator.validate_update(table, where_columns)

        if errors:
            return jsonify({
                'success': False,
                'errors': errors,
                'sql': None
            }), 400

        # Gera o SQL
        sql = sql_generator.generate_update(table, where_columns)

        return jsonify({
            'success': True,
            'errors': [],
            'sql': sql
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'errors': [f"Erro inesperado: {str(e)}"],
            'sql': None
        }), 500

@app.route('/api/generate/select', methods=['POST'])
def generate_select():
    """
    Endpoint para gerar script SELECT com JOIN.

    Espera receber um JSON com:
    {
        "schema": "nome_do_schema",
        "table": "nome_da_tabela",
        "columns": ["col1", "col2"],
        "where_columns": ["id"],
        "joins": [
            {
                "schema": "schema_join",
                "table": "tabela_join",
                "main_column": "coluna_principal",
                "join_column": "coluna_join",
                "join_type": "INNER"
            }
        ]
    }

    Returns:
        JSON: Contém o SQL gerado ou lista de erros.
    """
    try:
        data = request.get_json()

        # Cria a tabela principal
        main_table = Table(
            schema=data.get('schema', ''),
            name=data.get('table', '')
        )

        # Adiciona colunas para condições WHERE
        for col_data in data.get('columns', []):
            # Se a coluna for string (apenas nome) cria sem valor
            if isinstance(col_data, str):
                column = Column(name=col_data, value="")
            else:
                column = Column(
                    name=col_data.get('name', ''),
                    value=col_data.get('value', '')
                )
            main_table.add_column(column)

        # Processa os JOINs
        joins = []
        for join_data in data.get('joins', []):
            # Cria a tabela do JOIN
            join_table = Table(
                schema=join_data.get('schema', ''),
                name=join_data.get('table', '')
            )

            # Cria o objeto Join
            join_obj = Join(
                join_table=join_table,
                main_column=join_data.get('main_column', ''),
                join_column=join_data.get('join_column', ''),
                join_type=join_data.get('join_type', Join.INNER_JOIN)
            )
            joins.append(join_obj)

        # Obtém as colunas para o WHERE
        where_columns = data.get('where_columns', [])

        # Obtém as colunas a serem selecionadas
        columns_to_select = data.get('select_columns', ['*'])

        # Valida os dados
        errors = Validator.validate_select(main_table, joins)

        if errors:
            return jsonify({
                'success': False,
                'errors': errors,
                'sql': None
            }), 400

        # Gera o SQL
        sql = sql_generator.generate_select(
            main_table,
            columns_to_select,
            where_columns,
            joins
        )

        return jsonify({
            'success': True,
            'errors': [],
            'sql': sql
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'errors': [f"Erro inesperado: {str(e)}"],
            'sql': None
        }), 500

@app.route('/api/generate/delete', methods=['POST'])
def generate_delete():
    """
    Endpoint para gerar script DELETE.

    Espera receber um JSON com:
    {
        "schema": "nome_do_schema",
        "table": "nome_da_tabela",
        "columns": [
            {"name": "id", "value": "1"}
        ],
        "where_columns": ["id"]
    }

    Returns:
        JSON: Contém o SQL gerado ou lista de erros.
    """
    try:
        data = request.get_json()

        # Cria o objeto Table
        table = Table(
            schema=data.get('schema', ''),
            name=data.get('table', '')
        )

        # Adiciona as colunas
        for col_data in data.get('columns', []):
            column = Column(
                name=col_data.get('name', ''),
                value=col_data.get('value', '')
            )
            table.add_column(column)

        # Obtém as colunas para o WHERE
        where_columns = data.get('where_columns', [])

        # Valida os dados
        errors = Validator.validate_delete(table, where_columns)

        if errors:
            return jsonify({
                'success': False,
                'errors': errors,
                'sql': None
            }), 400

        # Gera o SQL
        sql = sql_generator.generate_delete(table, where_columns)

        return jsonify({
            'success': True,
            'errors': [],
            'sql': sql
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'errors': [f"Erro inesperado: {str(e)}"],
            'sql': None
        }), 500

if __name__ == '__main__':
    """
    Ponto de entrada da aplicação.
    Executa o servidor Flask em modo debug.
    """
    app.run(debug=True, host='0.0.0.0', port=5000)