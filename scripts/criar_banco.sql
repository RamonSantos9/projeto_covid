-- Script para criar o banco de dados COVID-19

-- Cria o banco de dados se não existir
CREATE DATABASE IF NOT EXISTS covid19_brasil
CHARACTER SET utf8mb4 
COLLATE utf8mb4_unicode_ci;

-- Usa o banco de dados
USE covid19_brasil;

-- Cria a tabela casos_covid
CREATE TABLE IF NOT EXISTS casos_covid (
    id INT AUTO_INCREMENT PRIMARY KEY,
    city VARCHAR(100) NOT NULL,
    state VARCHAR(50) NOT NULL,
    confirmed INT NOT NULL DEFAULT 0,
    deaths INT NOT NULL DEFAULT 0,
    estimated_population INT NOT NULL DEFAULT 0,
    date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Índices para melhorar performance das consultas (sem chave única)
    INDEX idx_city (city),
    INDEX idx_state (state),
    INDEX idx_date (date),
    INDEX idx_confirmed (confirmed),
    INDEX idx_deaths (deaths)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Mostra informações sobre a tabela criada
DESCRIBE casos_covid;

-- Verifica se a tabela foi criada
SHOW TABLES;

-- Mostra o status do banco
SELECT 
    DATABASE() as banco_atual,
    COUNT(*) as total_tabelas
FROM information_schema.tables 
WHERE table_schema = 'covid19_brasil';
