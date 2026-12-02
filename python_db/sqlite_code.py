import sqlalchemy as db
from sqlalchemy.sql.functions import current_timestamp, func

from pathlib import Path
import sqlite3

# Get the root project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Reference the database
DB_PATH = BASE_DIR / "db" / "wlcnursing.db"

# Create SQLAlchemy database URL
DATABASE_URL = f"sqlite:///{DB_PATH.as_posix()}"


def get_user(username, pswd):
    # connect the database
    engine = db.create_engine(DATABASE_URL, echo=False)
    conn = engine.connect()
    metadata = db.MetaData()
    user = db.Table('user', metadata, autoload_with=engine)

    query = (
        db.select(
            user
        )
        .where(
            user.c.username == username,
            user.c.password == pswd
        )
    )

    result_proxy = conn.execute(query)
    result_set = result_proxy.fetchone()

    if result_set is None:
        return None

    # return tuple data
    ID, username, password, inserted_on, last_login = result_set

    return {
        "ID": ID,
        "username": username,
        "password": password,
        "inserted_on": inserted_on,
        "last_login": last_login
    }

def database_get_patient(username):
    # connect the database
    engine = db.create_engine(DATABASE_URL, echo=False)
    conn = engine.connect()
    metadata = db.MetaData()
    patient = db.Table('patient', metadata, autoload_with=engine)
    user_patient = db.Table('user_patient', metadata, autoload_with=engine)
    user = db.Table('user', metadata, autoload_with=engine)

    query = (
        db.select(
            patient
        )
        .where(
            user.c.username == username,
            patient.c.ID == user_patient.c.patient_id,
            user_patient.c.user_id == user.c.ID,
        )
    )

    result_proxy = conn.execute(query)
    result_set = result_proxy.fetchall()

    patients = [
        {
            "ID": row[0],
            "first_name": row[1],
            "last_name": row[2],
            "date_of_birth": row[3]
        }
        # for row in patient_info
        for row in result_set
    ]

    return patients

def database_get_drug(patient_name):
    # connect the database
    engine = db.create_engine(DATABASE_URL, echo=False)
    conn = engine.connect()
    metadata = db.MetaData()
    patient = db.Table('patient', metadata, autoload_with=engine)
    patient_drug = db.Table('patient_drug', metadata, autoload_with=engine)
    drug = db.Table('drug', metadata, autoload_with=engine)

    query = (
        db.select(
            drug
        )
        .where(
            patient.c.first_name == patient_name,
            drug.c.ID == patient_drug.c.drug_id,
            patient_drug.c.patient_id == patient.c.ID,
        )
    )

    result_proxy = conn.execute(query)
    result_set = result_proxy.fetchall()

    drugs = [
        {
            "name": row.name,
            "drawer_num": row.drawer_num,
        }
        for row in result_set
    ]

    return drugs

def database_update_last_login(username):
    # connect the database
    engine = db.create_engine(DATABASE_URL, echo=False)
    metadata = db.MetaData()
    user = db.Table('user', metadata, autoload_with=engine)

    query = (
        db.update(user)
        .where(user.c.username == username)
        # .values(last_login = func.current_timestamp())
        .values(last_login=func.datetime('now', 'localtime'))
    )

    with engine.begin() as conn:
        conn.execute(query)
        conn.commit()

def database_update_drug_count(drug_name):
    # connect the database
    engine = db.create_engine(DATABASE_URL, echo=False)
    metadata = db.MetaData()
    drug = db.Table('drug', metadata, autoload_with=engine)

    query = (
        db.update(drug)
        .where(drug.c.name == drug_name)
        .values(drug_count = drug.c.drug_count + 1)
    )

    with engine.begin() as conn:
        conn.execute(query)
        conn.commit()
