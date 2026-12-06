import os
import uuid
from flask import Blueprint, render_template, session, redirect, url_for, flash, request, current_app
from app.models.user import User
from app import db
from app.controllers.user_controller import arquivo_permitido

admin_bp = Blueprint('admin', __name__)

def verificar_admin():
    if 'user_id' not in session:
        flash('Efetue o login primeiro.', 'warning')
        return redirect(url_for('auth.login'))

    usuario_logado = db.session.get(User, session['user_id']) if hasattr(db.session, 'get') else User.query.get(session['user_id'])
    if not usuario_logado:
        session.clear()
        flash('Sessão inválida. Efetue o login novamente.', 'warning')
        return redirect(url_for('auth.login'))

    session['user_nome'] = usuario_logado.nome
    session['user_tipo'] = usuario_logado.tipo_usuario

    if usuario_logado.tipo_usuario != 'admin':
        flash('Acesso negado! Recurso exclusivo para administradores.', 'danger')
        return redirect(url_for('user.index'))

    return None

# [R] Listar Usuários
@admin_bp.route('/admin/usuarios')
def lista_usuarios():
    bloqueio = verificar_admin()
    if bloqueio:
        return bloqueio

    usuarios = User.query.order_by(User.id.asc()).all()
    return render_template('admin_lista.html', usuarios=usuarios)

# [C] Criar Usuário pelo Painel Admin
@admin_bp.route('/admin/usuarios/novo', methods=['POST'])
def novo_usuario():
    bloqueio = verificar_admin()
    if bloqueio:
        return bloqueio

    nome = (request.form.get('nome') or '').strip()
    email = (request.form.get('email') or '').strip().lower()
    senha = (request.form.get('senha') or '').strip()
    tipo = (request.form.get('tipo_usuario') or 'comum').strip()

    if not nome or not email or not senha:
        flash('Nome, e-mail e senha são obrigatórios.', 'danger')
        return redirect(url_for('admin.lista_usuarios'))

    if tipo not in {'admin', 'comum'}:
        flash('Tipo de usuário inválido.', 'danger')
        return redirect(url_for('admin.lista_usuarios'))

    if User.query.filter_by(email=email).first():
        flash('Já existe um usuário cadastrado com este e-mail.', 'danger')
        return redirect(url_for('admin.lista_usuarios'))

    foto_nome = 'default-avatar.svg'
    if 'foto' in request.files:
        file = request.files['foto']
        if file and file.filename != '':
            if not arquivo_permitido(file.filename):
                flash('Formato de imagem não permitido. Use PNG, JPG, JPEG, WEBP ou GIF.', 'danger')
                return redirect(url_for('admin.lista_usuarios'))

            ext = file.filename.rsplit('.', 1)[1].lower()
            foto_nome = f"{uuid.uuid4().hex}.{ext}"
            os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)
            file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], foto_nome))

    usuario = User(nome=nome, email=email, senha=senha, tipo_usuario=tipo, foto_perfil=foto_nome)
    db.session.add(usuario)
    db.session.commit()

    flash(f'Usuário "{nome}" cadastrado com sucesso!', 'success')
    return redirect(url_for('admin.lista_usuarios'))

# [U] Editar Usuário pelo Painel Admin
@admin_bp.route('/admin/usuarios/editar/<int:id>', methods=['POST'])
def editar_usuario(id):
    bloqueio = verificar_admin()
    if bloqueio:
        return bloqueio

    usuario = db.session.get(User, id) if hasattr(db.session, 'get') else User.query.get(id)
    if not usuario:
        flash('Usuário não encontrado.', 'danger')
        return redirect(url_for('admin.lista_usuarios'))

    nome = (request.form.get('nome') or '').strip()
    email = (request.form.get('email') or '').strip().lower()
    nova_senha = (request.form.get('senha') or '').strip()
    tipo = (request.form.get('tipo_usuario') or '').strip()

    # Verifica se e-mail mudou e já pertence a outro usuário
    if email and email != usuario.email and User.query.filter_by(email=email).first():
        flash('Este e-mail já está sendo utilizado por outro usuário.', 'danger')
        return redirect(url_for('admin.lista_usuarios'))

    if tipo and tipo not in {'admin', 'comum'}:
        flash('Tipo de usuário inválido.', 'danger')
        return redirect(url_for('admin.lista_usuarios'))

    if nome:
        usuario.nome = nome
    if email:
        usuario.email = email
    if tipo:
        usuario.tipo_usuario = tipo
    if nova_senha:
        usuario.senha = nova_senha

    if 'foto' in request.files:
        file = request.files['foto']
        if file and file.filename != '':
            if not arquivo_permitido(file.filename):
                flash('Formato de imagem não permitido. Use PNG, JPG, JPEG, WEBP ou GIF.', 'danger')
                return redirect(url_for('admin.lista_usuarios'))

            ext = file.filename.rsplit('.', 1)[1].lower()
            foto_nome = f"{uuid.uuid4().hex}.{ext}"
            os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)
            file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], foto_nome))
            usuario.foto_perfil = foto_nome

    db.session.commit()

    if usuario.id == session.get('user_id'):
        session['user_nome'] = usuario.nome
        session['user_tipo'] = usuario.tipo_usuario

    flash(f'Usuário "{usuario.nome}" atualizado com sucesso!', 'success')
    return redirect(url_for('admin.lista_usuarios'))

# [D] Excluir Usuário pelo Painel Admin
@admin_bp.route('/admin/usuarios/excluir/<int:id>', methods=['POST'])
def excluir_usuario(id):
    bloqueio = verificar_admin()
    if bloqueio:
        return bloqueio

    # Impede que o administrador exclua sua própria conta ativa
    if id == session.get('user_id'):
        flash('Você não pode excluir a sua própria conta logada.', 'danger')
        return redirect(url_for('admin.lista_usuarios'))

    usuario = db.session.get(User, id) if hasattr(db.session, 'get') else User.query.get(id)
    if not usuario:
        flash('Usuário não encontrado.', 'danger')
        return redirect(url_for('admin.lista_usuarios'))

    nome_removido = usuario.nome
    db.session.delete(usuario)
    db.session.commit()

    flash(f'Usuário "{nome_removido}" excluído com sucesso do banco de dados.', 'success')
    return redirect(url_for('admin.lista_usuarios'))
