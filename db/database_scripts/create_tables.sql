DROP TABLE IF EXISTS user;
DROP TABLE IF EXISTS patient;
DROP TABLE IF EXISTS user_patient;
DROP TABLE IF EXISTS drug;
DROP TABLE IF EXISTS patient_drug;

--create tables

CREATE TABLE user(
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    password TEXT NOT NULL,
    inserted_on TEXT DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE patient(
    ID INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    date_of_birth TEXT NOT NULL
);

CREATE TABLE user_patient (
    user_id INTEGER,
    patient_id INTEGER,

    PRIMARY KEY (user_id, patient_id),

    FOREIGN KEY (user_id)
        REFERENCES user(ID),
    FOREIGN KEY (patient_id)
        REFERENCES patient(ID)
);

CREATE TABLE drug(
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    drawer_num INTEGER NOT NULL,
    dosage INTEGER NOT NULL,
    route TEXT NOT NULL,
    start_hour INTEGER NOT NULL,
    current_hour INTEGER NOT NULL,
    frequency INTEGER NOT NULL,
    drug_count INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE patient_drug(
    patient_id INTEGER,
    drug_id INTEGER,

    PRIMARY KEY (patient_id, drug_id),

    FOREIGN KEY (patient_id)
        REFERENCES patient(ID)
    FOREIGN KEY (drug_id)
        REFERENCES drug(ID)
);