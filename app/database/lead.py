
import sqlite3
from app.database.registration import get_connection


# Create Lead Table
def create_lead_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            company_name TEXT,
            requirement TEXT,
            status TEXT DEFAULT 'New',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


# Add Lead
def add_lead(full_name, email, phone, company_name, requirement):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO leads (
            full_name, email, phone, company_name, requirement
        )
        VALUES (?, ?, ?, ?, ?)
    """, (full_name, email, phone, company_name, requirement))

    conn.commit()
    lead_id = cursor.lastrowid
    conn.close()

    return lead_id


# Get All Leads
def get_all_leads():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM leads ORDER BY id DESC")

    leads = cursor.fetchall()
    conn.close()

    return [dict(lead) for lead in leads]


# Get Lead By ID
def get_lead_by_id(lead_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM leads WHERE id = ?",
        (lead_id,)
    )

    lead = cursor.fetchone()
    conn.close()

    return dict(lead) if lead else None


# Update Lead
def update_lead(lead_id, full_name, email, phone, company_name, requirement):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE leads
        SET full_name = ?,
            email = ?,
            phone = ?,
            company_name = ?,
            requirement = ?
        WHERE id = ?
    """, (
        full_name, email, phone,
        company_name, requirement, lead_id
    ))

    conn.commit()
    updated = cursor.rowcount > 0
    conn.close()

    return updated

# Get Total Leads Count
def get_total_leads():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM leads")

    total = cursor.fetchone()[0]

    conn.close()

    return total


# Delete Lead
def delete_lead(lead_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM leads WHERE id = ?",
        (lead_id,)
    )

    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()

    return deleted
