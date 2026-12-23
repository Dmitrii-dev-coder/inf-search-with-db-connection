-- Создание таблицы самолётов
-- Хранит информацию о воздушных судах, находящихся в воздухе

CREATE TABLE IF NOT EXISTS aeroplanes (
    id SERIAL PRIMARY KEY,
    icao24 VARCHAR(12) NOT NULL,
    callsign VARCHAR(10),
    country VARCHAR(50),
    longitude FLOAT,
    latitude FLOAT,
    velocity FLOAT,
    altitude FLOAT,
    last_contact INTEGER
);
