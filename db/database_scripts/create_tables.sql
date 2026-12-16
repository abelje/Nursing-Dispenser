--create tables

CREATE TABLE IF NOT EXISTS user(
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    password TEXT NOT NULL,
    inserted_on TEXT DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS patient(
    ID INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    date_of_birth TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS user_patient (
    user_id INTEGER,
    patient_id INTEGER,

    PRIMARY KEY (user_id, patient_id),

    FOREIGN KEY (user_id)
        REFERENCES user(ID),
    FOREIGN KEY (patient_id)
        REFERENCES patient(ID)
);

CREATE TABLE IF NOT EXISTS drug(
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

CREATE TABLE IF NOT EXISTS patient_drug(
    patient_id INTEGER,
    drug_id INTEGER,

    PRIMARY KEY (patient_id, drug_id),

    FOREIGN KEY (patient_id)
        REFERENCES patient(ID)
    FOREIGN KEY (drug_id)
        REFERENCES drug(ID)
);