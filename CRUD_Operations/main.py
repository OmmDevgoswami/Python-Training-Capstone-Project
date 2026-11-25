
import sqlite3
from pathlib import Path
from datetime import datetime
from pydantic_models import CrimeCreate, CrimeUpdate
from fastapi import FastAPI, HTTPException, Query

DB_PATH = "chicago_crime.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

app = FastAPI(
    title = "Chicago Crime Data API",
    description = "REST API for managing Chicago crime records",
    version = "1.0.0"
)

def parse_date(date_value):
    """Accept ISO dates and original M/D/YYYY format."""
    for date_format in ("%Y-%m-%d", "%m/%d/%Y"):
        try:
            return datetime.strptime(date_value, date_format)
        except ValueError:
            continue

    raise HTTPException(status_code = 400, detail = "Invalid date. Use YYYY-MM-DD or M/D/YYYY.")

def generate_date_features(data):
    if "date" in data:
        if data["date"] is None:
            raise HTTPException(status_code = 400, detail = "Date cannot be null")

        parsed_date = parse_date(data["date"])

        data["crime_year"] = parsed_date.year
        data["Year"] = parsed_date.year
        data["Month"] = parsed_date.month
        data["DayOfWeek"] = parsed_date.strftime("%A")

    return data

@app.get("/")
def home():
    """ 
    This is the default route made to welcome thew users !! 
    """
    return {
        "message": "Welcome to Chicago Crime Data API",
        "documentation": "/docs"
    }

@app.get("/crimes")
def get_all_crimes(
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0)):
    """ 
    This endpoint is used to retrive all the data present in the Master-dataset and display them.
    Here, for default only 100 entries are displayed.
    This demonstrates the 'READ'-operation of CRUD.
    """
    conn = get_db()
    try:
        records = conn.execute("""
            SELECT *
            FROM chicago_crime
            ORDER BY case_number
            LIMIT ? OFFSET ?
        """, (limit, offset)).fetchall()
        return {"total_returned": len(records), "records": [dict(row) for row in records]}

    finally:
        conn.close()

@app.get("/crimes/{id}")
def get_crime(id: int):
    """
    This endpoint is used to retrive a single entry from the Master-dataset.
    It uses the 'id' column <int>-type as parameter, to retrive the desired row entry.
    This demonstrates the 'READ'-operation of CRUD.
    """
    conn = get_db()
    try:
        record = conn.execute("""
            SELECT *
            FROM chicago_crime
            WHERE id = ?
        """, (id,)).fetchone()

        if record is None:
            raise HTTPException(status_code = 404, detail = "Crime record not found")
        return dict(record)

    finally:
        conn.close()

@app.post("/crimes", status_code = 201)
def create_crime(crime: CrimeCreate):
    """
    This endpoint is used to upload the data into the Master-dataset.
    It requires all of it's fields to be filled for successful upload.
    This demonstrates the 'CREATE'-operation of CRUD.
    """
    data = crime.model_dump()

    parsed_date = parse_date(data["date"])
    data["crime_year"] = parsed_date.year
    data["Year"] = parsed_date.year
    data["Month"] = parsed_date.month
    data["DayOfWeek"] = parsed_date.strftime("%A")

    columns = list(data.keys())
    values = list(data.values())

    placeholders = ", ".join(["?"] * len(columns))
    column_names = ", ".join(columns)

    query = f"""
        INSERT INTO chicago_crime ({column_names})
        VALUES ({placeholders})"""

    conn = get_db()
    try:
        conn.execute(query, values)

        record = conn.execute("""
            SELECT *
            FROM chicago_crime
            WHERE case_number = ?
        """, (crime.case_number,)).fetchone()
        conn.commit()

        return {"message": "Crime record created successfully", "record": dict(record)}

    except sqlite3.IntegrityError:
        raise HTTPException(status_code = 409, detail = "Case number already exists or a database constraint failed")

    finally:
        conn.close()

def update_record(id, data):
    if not data:
        raise HTTPException(status_code = 400, detail = "Provide at least one field to update")

    data = generate_date_features(data)
    columns = list(data.keys())
    set_clause = ", ".join([f"{column} = ?" for column in columns])

    values = list(data.values())
    values.append(id)

    conn = get_db()
    try:
        existing = conn.execute("""
            SELECT id
            FROM chicago_crime
            WHERE id = ?
        """, (id,)).fetchone()

        if existing is None:
            raise HTTPException(
                status_code=404,
                detail="Crime record not found"
            )

        conn.execute(
            f"""
            UPDATE chicago_crime
            SET {set_clause}
            WHERE id = ?
            """,
            values
        )

        updated_record = conn.execute("""
            SELECT *
            FROM chicago_crime
            WHERE id = ?
        """, (id,)).fetchone()

        conn.commit()

        return {"message": "Crime record updated successfully", "record": dict(updated_record)}

    finally:
        conn.close()

@app.put("/crimes/{id}")
def update_crime_put(id: int, crime: CrimeUpdate):
    """
    This endpoint is used to reupload/replace the exisitng data present in the Master-dataset.
    It uses the 'id' column <int>-type as parameter, to retrive the desired row entry.
    It requires all of it's fields to be filled for successful updation.
    This demonstrates the 'UPDATE'-operation of CRUD.
    """
    data = crime.model_dump(exclude_unset=True)
    return update_record(id, data)

@app.patch("/crimes/{id}")
def update_crime_patch(id: int, crime: CrimeUpdate):
    """
    This endpoint is used to update/partial-replacement of the exisitng data present in the Master-dataset.
    It uses the 'id' column <int>-type as parameter, to retrive the desired row entry.
    It requires only required fields to be filled for successful updation.
    This demonstrates the 'UPDATE'-operation of CRUD.
    """
    data = crime.model_dump(exclude_unset=True)
    return update_record(id, data)

@app.delete("/crimes/{id}")
def delete_crime(id: int):
    """
    This endpoint is used to delete/remove the whole row of the exisitng data from the Master-dataset.
    It uses the 'id' column <int>-type as parameter, to retrive the desired row entry.
    This demonstrates the 'DELETE'-operation of CRUD.
    """
    conn = get_db()
    try:
        record = conn.execute("""
            SELECT *
            FROM chicago_crime
            WHERE id = ?
        """, (id,)).fetchone()

        if record is None:
            raise HTTPException(
                status_code = 404, detail = "Crime record not found")

        conn.execute("""
            DELETE FROM chicago_crime
            WHERE id = ?
        """, (id,))

        conn.commit()
        return {"message": "Crime record deleted successfully", "deleted_id": id}

    finally:
        conn.close()
