import pytest
from app_model import db, schema, users
@pytest.fixture
def conn(tmp_path):
    c = db.connect_database(str(tmp_path / "t.db"))
    schema.create_user_table(c)
    yield c
    c.close()
def test_hash():
    assert users.generate_hash("pw") != "pw"
def test_salt():
    assert users.generate_hash("pw") != users.generate_hash("pw")
def test_checkpw_true():
    assert users.is_valid_hash("pw", users.generate_hash("pw"))
def test_checkpw_false():
    assert not users.is_valid_hash("bad", users.generate_hash("pw"))
def test_register_login(conn):
    users.register_user(conn, "alice", "password123")
    assert users.login_user(conn, "alice", "password123")[0]
    assert not users.login_user(conn, "alice", "wrong")[0]
def test_duplicate(conn):
    users.register_user(conn , "bob", "password123")
    assert not users.register_user(conn, "bob", "password456")[0]
def test_crud(conn):
    users.register_user(conn, "dave", "password123")
    users.update_role(conn, "dave", "admin")
    assert users.get_user(conn, "dave") ["role"] == "admin"
    users.delete_user(conn, "dave")
    assert users.get_user(conn, "dave") is None
def test_sql_injection(conn):
    evil = "'; DROP TABLE users; --"
    users.register_user(conn, evil, "password123")
    assert users.get_user(conn, evil) and len(users.get_all_users(conn)) == 1

