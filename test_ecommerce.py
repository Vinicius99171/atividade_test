import pytest
import sqlite3

@pytest.fixture
def db_produtos():
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            preco REAL
        )
    """)

    conexao.commit()

    
    yield conexao

    # teardown
    conexao.close()


@pytest.fixture(scope="session")
def db_logs():
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE auditoria (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            evento TEXT
        )
    """)

    conexao.commit()


    yield conexao

    # teardown
    conexao.close()



def test_inserir_produto(db_produtos):
    cursor = db_produtos.cursor()

    cursor.execute("""
        INSERT INTO produtos (nome, preco)
        VALUES (?, ?)
    """, ("Notebook", 3500.00))

    db_produtos.commit()

    cursor.execute("SELECT * FROM produtos")
    produto = cursor.fetchone()

    assert produto[1] == "Notebook"
    assert produto[2] == 3500.00



def test_banco_produtos_vazio(db_produtos):
    cursor = db_produtos.cursor()

    cursor.execute("SELECT COUNT(*) FROM produtos")
    quantidade = cursor.fetchone()[0]

    assert quantidade == 0



def test_registrar_log(db_logs):
    cursor = db_logs.cursor()

    cursor.execute("""
        INSERT INTO auditoria (evento)
        VALUES (?)
    """, ("Produto cadastrado",))

    db_logs.commit()

    cursor.execute("SELECT * FROM auditoria")
    log = cursor.fetchone()

    assert log[1] == "Produto cadastrado"


def test_logs_compartilhados(db_logs):
    cursor = db_logs.cursor()

    cursor.execute("SELECT COUNT(*) FROM auditoria")
    quantidade = cursor.fetchone()[0]

    assert quantidade >= 1