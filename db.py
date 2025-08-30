from sqlalchemy import create_engine, text
import pandas as pd

# Database connection
engine = create_engine("sqlite:///food_waste.db", echo=False)

# Load CSVs into SQL tables
def load_data():
    providers = pd.read_csv("providers_data.csv")
    receivers = pd.read_csv("receivers_data.csv")
    food_listings = pd.read_csv("food_listings_data.csv")
    claims = pd.read_csv("claims_data.csv")

    providers.to_sql("providers", engine, if_exists="replace", index=False)
    receivers.to_sql("receivers", engine, if_exists="replace", index=False)
    food_listings.to_sql("food_listings", engine, if_exists="replace", index=False)
    claims.to_sql("claims", engine, if_exists="replace", index=False)

def run_query(query: str):
    """Run safe SQL query and return DataFrame"""
    try:
        with engine.connect() as conn:
            return pd.read_sql(text(query), conn)
    except Exception as e:
        print("❌ SQL Error:", e)
        return pd.DataFrame()  # return empty instead of crashing

def create_food(food_name, qty, expiry, provider_id, provider_type, location, food_type, meal_type):
    query = text("""
        INSERT INTO food_listings
        (Food_Name, Quantity, Expiry_Date, Provider_ID, Provider_Type, Location, Food_Type, Meal_Type)
        VALUES (:food_name, :qty, :expiry, :provider_id, :provider_type, :location, :food_type, :meal_type)
    """)
    with engine.begin() as conn:
        conn.execute(query, {
            "food_name": food_name,
            "qty": qty,
            "expiry": str(expiry),
            "provider_id": provider_id,
            "provider_type": provider_type,
            "location": location,
            "food_type": food_type,
            "meal_type": meal_type
        })

def read_food():
    try:
        return run_query("SELECT * FROM food_listings")
    except:
        return pd.DataFrame()

def update_food(food_id, qty):
    query = text("UPDATE food_listings SET Quantity = :qty WHERE Food_ID = :food_id")
    with engine.begin() as conn:
        conn.execute(query, {"qty": qty, "food_id": food_id})

def delete_food(food_id):
    query = text("DELETE FROM food_listings WHERE Food_ID = :food_id")
    with engine.begin() as conn:
        conn.execute(query, {"food_id": food_id})
