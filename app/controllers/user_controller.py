import os
import uuid
from flask import Blueprint, render_template, session, redirect, url_for, flash, request, current_app
from app.models.user import User
from app import db

user_bp = Blueprint('user', __name__)

EXTENSOES_PERMITIDAS = {'png', 'jpg', 'jpeg', 'webp', 'gif'}

def arquivo_permitido(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in EXTENSOES_PERMITIDAS

@user_bp.route('/')
def index():
    return render_template('index.html')

@user_bp.route('/perfil', methods=['GET', 'POST'])
def perfil():
    if 'user_id' not in session:
        flash('Acesso restrito. Efetue o login para continuar.', 'warning')
        return redirect(url_for('auth.login'))

    usuario = db.session.get(User, session['user_id']) if hasattr(db.session, 'get') else User.query.get(session['user_id'])
    
    if not usuario:
        session.clear()
        return redirect(url_for('auth.login'))

    if request.method == 'POST':
        nome = request.form.get('nome')
        nova_senha = request.form.get('senha')

        if nome:
            usuario.nome = nome.strip()
            session['user_nome'] = usuario.nome

        if nova_senha and nova_senha.strip():
            usuario.senha = nova_senha.strip()

        # Upload da foto de perfil
        if 'foto' in request.files:
            file = request.files['foto']
            if file and file.filename != '':
                if not arquivo_permitido(file.filename):
                    flash('Formato de imagem não permitido. Use PNG, JPG, JPEG, WEBP ou GIF.', 'danger')
                    return redirect(url_for('user.perfil'))

                ext = file.filename.rsplit('.', 1)[1].lower()
                nome_seguro = f"{uuid.uuid4().hex}.{ext}"
                caminho_salvar = os.path.join(current_app.config['UPLOAD_FOLDER'], nome_seguro)

                os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)
                file.save(caminho_salvar)
                usuario.foto_perfil = nome_seguro

        db.session.commit()
        flash('Perfil atualizado com sucesso!', 'success')
        return redirect(url_for('user.perfil'))

    return render_template('perfil.html', usuario=usuario)
