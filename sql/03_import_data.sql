USE palworld_database;

-- On charge le CSV des attributs de combat dans la table combat_attribute
-- On saute la première ligne du fichier (qui contient l'en-tête)
LOAD DATA LOCAL INFILE 'C:/school/Analyse_des_pals/data/Palworld_Data--Palu combat attribute table.csv'
INTO TABLE combat_attribute
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

-- competences de travail
LOAD DATA LOCAL INFILE 'C:/school/Analyse_des_pals/data/Palworld_Data-Palu Job Skills Table.csv'
INTO TABLE job_skill
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

-- attributs caches
LOAD DATA LOCAL INFILE 'C:/school/Analyse_des_pals/data/Palworld_Data-hide pallu attributes.csv'
INTO TABLE hidden_attribute
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

-- zones dapparition
LOAD DATA LOCAL INFILE 'C:/school/Analyse_des_pals/data/Palworld_Data--Palu refresh level.csv'
INTO TABLE refresh_area
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

-- boss ordinaires
LOAD DATA LOCAL INFILE 'C:/school/Analyse_des_pals/data/Palworld_Data-comparison of ordinary BOSS attributes.csv'
INTO TABLE ordinary_boss_attribute
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

-- boss de tour
LOAD DATA LOCAL INFILE 'C:/school/Analyse_des_pals/data/Palworld_Data-Tower BOSS attribute comparison.csv'
INTO TABLE tower_boss_attribute
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

-- On vérifie en comptant le nombre de lignes dans chaque table
SELECT 'combat_attribute' AS table_name, COUNT(*) AS nb_rows FROM combat_attribute
UNION ALL
SELECT 'job_skill', COUNT(*) FROM job_skill
UNION ALL
SELECT 'hidden_attribute', COUNT(*) FROM hidden_attribute
UNION ALL
SELECT 'refresh_area', COUNT(*) FROM refresh_area
UNION ALL
SELECT 'ordinary_boss_attribute', COUNT(*) FROM ordinary_boss_attribute
UNION ALL
SELECT 'tower_boss_attribute', COUNT(*) FROM tower_boss_attribute;