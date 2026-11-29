import sys
import os
import io

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db

from app.models.user import User
from sqlalchemy import text

app = create_app()

with app.app_context():
    # Executa migração
    try:
        db.session.execute(text("ALTER TABLE usuarios ADD COLUMN foto_perfil VARCHAR(255) DEFAULT 'default-avatar.svg'"))
        db.session.commit()
    except Exception:
        db.session.rollback()

    client = app.test_client()

    # 1. Login como admin
    res_login = client.post('/login', data={'email': 'admin@email.com', 'senha': 'admin123'}, follow_redirects=True)
    assert res_login.status_code == 200

    # 2. [C] Criar novo usuário
    mock_file = (io.BytesIO(b'dummy image content'), 'avatar.png')
    res_novo = client.post('/admin/usuarios/novo', data={
        'nome': 'Novo Usuario Admin',
        'email': 'novoadmin@email.com',
        'senha': 'senha',
        'tipo_usuario': 'comum',
        'foto': mock_file
    }, follow_redirects=True)
    assert res_novo.status_code == 200
    assert 'Novo Usuario Admin' in res_novo.data.decode('utf-8')
    print('1. [C] Criar Usuário: OK')

    # 3. [U] Editar usuário criado
    novo_user = User.query.filter_by(email='novoadmin@email.com').first()
    res_edit = client.post(f'/admin/usuarios/editar/{novo_user.id}', data={
        'nome': 'Usuario Atualizado',
        'email': 'atualizado@email.com',
        'tipo_usuario': 'admin',
        'senha': 'novasenha123'
    }, follow_redirects=True)
    assert res_edit.status_code == 200
    assert 'Usuario Atualizado' in res_edit.data.decode('utf-8')
    print('2. [U] Editar Usuário: OK')

    # 4. [D] Excluir usuário criado
    res_del = client.post(f'/admin/usuarios/excluir/{novo_user.id}', follow_redirects=True)
    assert res_del.status_code == 200
    assert 'excluído com sucesso' in res_del.data.decode('utf-8')
    print('3. [D] Excluir Usuário: OK')

    # 5. Edição de Perfil próprio
    mock_avatar = (io.BytesIO(b'avatar upload test'), 'minha_foto.jpg')
    res_perfil = client.post('/perfil', data={
        'nome': 'Admin Nome Editado',
        'senha': 'admin123',
        'foto': mock_avatar
    }, follow_redirects=True)
    assert res_perfil.status_code == 200
    assert 'Perfil atualizado com sucesso' in res_perfil.data.decode('utf-8')
    print('4. Edicao de Perfil e Foto: OK')

print('SUCESSO: Todos os testes passaram perfeitamente!')
