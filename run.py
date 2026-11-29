import os
from sqlalchemy import text
from app import create_app, db
from app.models.user import User

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        # Garante a existência do diretório de uploads
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

        # Cria as tabelas automaticamente se não existirem
        db.create_all()

        # Migração para adicionar foto_perfil se a tabela já existia sem a coluna
        try:
            db.session.execute(text("ALTER TABLE usuarios ADD COLUMN foto_perfil VARCHAR(255) DEFAULT 'default-avatar.svg'"))
            db.session.commit()
        except Exception:
            db.session.rollback()

        # Seed inicial com base no script SQL do guia (página 16) caso não existam
        if not User.query.filter_by(email='admin@email.com').first():
            admin = User(
                nome='Administrador do Sistema',
                email='admin@email.com',
                senha='admin123',
                tipo_usuario='admin',
                foto_perfil='default-avatar.svg'
            )
            db.session.add(admin)

        if not User.query.filter_by(email='marlon@email.com').first():
            comum = User(
                nome='Marlon Silva',
                email='marlon@email.com',
                senha='senha123',
                tipo_usuario='comum',
                foto_perfil='default-avatar.svg'
            )
            db.session.add(comum)

        db.session.commit()

    # Inicia o servidor local com hot-reload ativo
    app.run(debug=True)
