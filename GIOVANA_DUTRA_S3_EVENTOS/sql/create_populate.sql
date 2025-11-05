-- Script de Criação e População do Banco (MySQL/SQLite)
-- Este script é para fins de documentação, como solicitado.

-- 1. Tabela de Usuários (para login no sistema)
-- No Django, esta tabela é a 'auth_user'
CREATE TABLE IF NOT EXISTS auth_user (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(150) NOT NULL UNIQUE,
    first_name VARCHAR(150),
    password VARCHAR(128) NOT NULL,
    is_superuser BOOLEAN DEFAULT 0
);

-- 2. Tabela de Eventos (core_evento)
CREATE TABLE IF NOT EXISTS core_evento (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo VARCHAR(150) NOT NULL,
    descricao TEXT,
    data_hora DATETIME NOT NULL,
    "local" VARCHAR(200),
    vagas_totais INTEGER NOT NULL CHECK (vagas_totais >= 0)
);

-- 3. Tabela de Participantes (core_participante)
CREATE TABLE IF NOT EXISTS core_participante (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    telefone VARCHAR(20)
);

-- 4. Tabela de Inscrições (core_inscricao)
CREATE TABLE IF NOT EXISTS core_inscricao (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data_hora_inscricao DATETIME NOT NULL,
    evento_id INTEGER NOT NULL,
    participante_id INTEGER NOT NULL,
    FOREIGN KEY (evento_id) REFERENCES core_evento (id) ON DELETE CASCADE,
    FOREIGN KEY (participante_id) REFERENCES core_participante (id) ON DELETE CASCADE,
    UNIQUE (evento_id, participante_id)
);

--- POPULAÇÃO (DADOS INICIAIS) ---

-- Usuário admin (senha: 'admin123' - hash de exemplo)
-- Para criar um usuário real, o professor deve usar: python manage.py createsuperuser
INSERT INTO auth_user (username, first_name, password, is_superuser)
VALUES ('admin', 'Administrador', 'pbkdf2_sha256$...', 1); 

-- Eventos de Exemplo
INSERT INTO core_evento (titulo, descricao, data_hora, "local", vagas_totais)
VALUES
('Feira de Ciências', 'Apresentação dos projetos de ciências.', '2025-11-10 09:00:00', 'Ginásio', 100),
('Palestra de Robótica', 'Introdução à robótica com a equipe da escola.', '2025-11-15 14:00:00', 'Auditório B', 50),
('Workshop de Python', 'Primeiros passos em Python.', '2025-11-22 13:00:00', 'Lab 1', 2);

-- Participantes de Exemplo
INSERT INTO core_participante (nome, email, telefone)
VALUES
('Ana Silva', 'ana.silva@email.com', '11988887777'),
('Bruno Costa', 'bruno.costa@email.com', '21977776666');

-- Inscrição de Exemplo
INSERT INTO core_inscricao (evento_id, participante_id, data_hora_inscricao)
VALUES
(3, 1, '2025-10-20 10:30:00'); -- Ana no Workshop de Python