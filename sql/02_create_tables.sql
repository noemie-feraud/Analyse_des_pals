USE palworld_database;

-- On crée nos 6 tables vides, une pour chaque CSV qu'on va importer
-- Toutes les colonnes sont en TEXT pour l'instant : on a vu que les fichiers
-- sont mal formatés, donc on importe tout en texte et on nettoiera après

-- attributs de combat (50 colonnes)
CREATE TABLE combat_attribute (
    col_1 TEXT, col_2 TEXT, col_3 TEXT, col_4 TEXT, col_5 TEXT,
    col_6 TEXT, col_7 TEXT, col_8 TEXT, col_9 TEXT, col_10 TEXT,
    col_11 TEXT, col_12 TEXT, col_13 TEXT, col_14 TEXT, col_15 TEXT,
    col_16 TEXT, col_17 TEXT, col_18 TEXT, col_19 TEXT, col_20 TEXT,
    col_21 TEXT, col_22 TEXT, col_23 TEXT, col_24 TEXT, col_25 TEXT,
    col_26 TEXT, col_27 TEXT, col_28 TEXT, col_29 TEXT, col_30 TEXT,
    col_31 TEXT, col_32 TEXT, col_33 TEXT, col_34 TEXT, col_35 TEXT,
    col_36 TEXT, col_37 TEXT, col_38 TEXT, col_39 TEXT, col_40 TEXT,
    col_41 TEXT, col_42 TEXT, col_43 TEXT, col_44 TEXT, col_45 TEXT,
    col_46 TEXT, col_47 TEXT, col_48 TEXT, col_49 TEXT, col_50 TEXT
);

-- compétences de travail (23 colonnes)
CREATE TABLE job_skill (
    col_1 TEXT, col_2 TEXT, col_3 TEXT, col_4 TEXT, col_5 TEXT,
    col_6 TEXT, col_7 TEXT, col_8 TEXT, col_9 TEXT, col_10 TEXT,
    col_11 TEXT, col_12 TEXT, col_13 TEXT, col_14 TEXT, col_15 TEXT,
    col_16 TEXT, col_17 TEXT, col_18 TEXT, col_19 TEXT, col_20 TEXT,
    col_21 TEXT, col_22 TEXT, col_23 TEXT
);

-- attributs cachés (71 colonnes)
CREATE TABLE hidden_attribute (
    col_1 TEXT, col_2 TEXT, col_3 TEXT, col_4 TEXT, col_5 TEXT,
    col_6 TEXT, col_7 TEXT, col_8 TEXT, col_9 TEXT, col_10 TEXT,
    col_11 TEXT, col_12 TEXT, col_13 TEXT, col_14 TEXT, col_15 TEXT,
    col_16 TEXT, col_17 TEXT, col_18 TEXT, col_19 TEXT, col_20 TEXT,
    col_21 TEXT, col_22 TEXT, col_23 TEXT, col_24 TEXT, col_25 TEXT,
    col_26 TEXT, col_27 TEXT, col_28 TEXT, col_29 TEXT, col_30 TEXT,
    col_31 TEXT, col_32 TEXT, col_33 TEXT, col_34 TEXT, col_35 TEXT,
    col_36 TEXT, col_37 TEXT, col_38 TEXT, col_39 TEXT, col_40 TEXT,
    col_41 TEXT, col_42 TEXT, col_43 TEXT, col_44 TEXT, col_45 TEXT,
    col_46 TEXT, col_47 TEXT, col_48 TEXT, col_49 TEXT, col_50 TEXT,
    col_51 TEXT, col_52 TEXT, col_53 TEXT, col_54 TEXT, col_55 TEXT,
    col_56 TEXT, col_57 TEXT, col_58 TEXT, col_59 TEXT, col_60 TEXT,
    col_61 TEXT, col_62 TEXT, col_63 TEXT, col_64 TEXT, col_65 TEXT,
    col_66 TEXT, col_67 TEXT, col_68 TEXT, col_69 TEXT, col_70 TEXT,
    col_71 TEXT
);

-- zones d'apparition (19 colonnes)
CREATE TABLE refresh_area (
    col_1 TEXT, col_2 TEXT, col_3 TEXT, col_4 TEXT, col_5 TEXT,
    col_6 TEXT, col_7 TEXT, col_8 TEXT, col_9 TEXT, col_10 TEXT,
    col_11 TEXT, col_12 TEXT, col_13 TEXT, col_14 TEXT, col_15 TEXT,
    col_16 TEXT, col_17 TEXT, col_18 TEXT, col_19 TEXT
);

-- boss ordinaires (8 colonnes)
CREATE TABLE ordinary_boss_attribute (
    col_1 TEXT, col_2 TEXT, col_3 TEXT, col_4 TEXT, col_5 TEXT,
    col_6 TEXT, col_7 TEXT, col_8 TEXT
);

-- boss de tour (11 colonnes)
CREATE TABLE tower_boss_attribute (
    col_1 TEXT, col_2 TEXT, col_3 TEXT, col_4 TEXT, col_5 TEXT,
    col_6 TEXT, col_7 TEXT, col_8 TEXT, col_9 TEXT, col_10 TEXT,
    col_11 TEXT
);

-- On vérifie que les 6 tables ont bien été créées
SHOW TABLES;