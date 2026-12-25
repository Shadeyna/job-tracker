import sqlite3 # python's build in database tool

DATABASE = "jobs.db" # storing name in global variable so it can be changed 

# opens database, creating a file if it does not exist
def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            job_type TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Applied',
            date_applied TEXT,
            application_deadline TEXT,
            location TEXT,
            link TEXT,
            notes TEXT
        )
""")
    conn.commit()
    conn.close()


def add_application(company, role, job_type, status, date_applied, application_deadline, location, link, notes):
    conn = get_connection()
    conn.execute(
        """
        INSERT INTO applications
        (company, role, job_type, status, date_applied, application_deadline, location, link, notes)
        VALUES (?,?,?,?,?,?,?,?,?)
        """,
        (company, role, job_type, status, date_applied, application_deadline, location, link, notes),
    )
    conn.commit()
    conn.close()



def delete_application(app_id):
    conn = get_connection()
    conn.execute(
        """
        DELETE FROM applications
        WHERE id = ?
        """,
        (app_id,),
    )
    conn.commit()
    conn.close()



def get_all_applications():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM applications ORDER BY id DESC").fetchall()
    conn.close()
    return rows



def get_application(app_id):
    conn = get_connection()
    row = conn.execute("SELECT * FROM applications WHERE id = ?", (app_id,),).fetchone()
    conn.close()
    return row



def update_application(app_id, company, role, job_type, status, date_applied, application_deadline, location, link, notes):
    conn = get_connection()
    conn.execute(
        """
        UPDATE applications
        SET company = ?, role = ?, job_type = ?, status = ?, date_applied = ?, application_deadline = ?, location = ?, link = ?, notes = ?
        WHERE id = ?
        """,
        (company, role, job_type, status, date_applied, application_deadline, location, link, notes, app_id),
    )
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database ready.")