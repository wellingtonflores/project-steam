CREATE TABLE IF NOT EXISTS steam_games (
    app_id INT PRIMARY KEY,
    name VARCHAR(250),
    price NUMERIC(10, 2),
    discount_count INT,
    avg_playtime_2_weeks INT,
    median_playtime_4ever INT,
    median_playtime_2_weeks INT,
    tags TEXT,
    estimated_owners_avg INT
);