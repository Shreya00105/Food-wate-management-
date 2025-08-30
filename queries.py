import pandas as pd
import sqlite3

def run_queries(db_path="food_waste.db"):
    conn = sqlite3.connect(db_path)


queries = {  
    # Providers & Receivers
    "Providers & Receivers per city": """
        SELECT p.City,
               COUNT(DISTINCT p.Provider_ID) AS Providers,
               COUNT(DISTINCT r.Receiver_ID) AS Receivers
        FROM providers p
        LEFT JOIN receivers r ON p.City = r.City
        GROUP BY p.City
    """,

    "Top Provider Type": """
        SELECT Type, COUNT(*) as Total
        FROM providers
        GROUP BY Type
        ORDER BY Total DESC
        LIMIT 1
    """,

    "Provider Contacts by City": """
        SELECT Name, Contact
        FROM providers
        WHERE City = 'Delhi'
    """,

    "Top Receivers": """
        SELECT r.Name, COUNT(c.Claim_ID) AS Total_Claims
        FROM receivers r
        JOIN claims c ON r.Receiver_ID = c.Receiver_ID
        GROUP BY r.Name
        ORDER BY Total_Claims DESC
    """,

    # Food Listings
    "Total Food Available": """
        SELECT SUM(Quantity) as Total_Food
        FROM food_listings
    """,

    "City with Most Listings": """
        SELECT Location, COUNT(*) as Listings
        FROM food_listings
        GROUP BY Location
        ORDER BY Listings DESC
        LIMIT 1
    """,

    "Most Common Food Types": """
        SELECT Food_Type, COUNT(*) as Count
        FROM food_listings
        GROUP BY Food_Type
        ORDER BY Count DESC
    """,

    # Claims
    "Claims per Food Item": """
        SELECT f.Food_Name, COUNT(c.Claim_ID) AS Claims
        FROM food_listings f
        JOIN claims c ON f.Food_ID = c.Food_ID
        GROUP BY f.Food_Name
    """,

    "Top Provider by Successful Claims": """
        SELECT p.Name, COUNT(c.Claim_ID) AS Success_Claims
        FROM providers p
        JOIN food_listings f ON p.Provider_ID = f.Provider_ID
        JOIN claims c ON f.Food_ID = c.Food_ID
        WHERE c.Status = 'Completed'
        GROUP BY p.Name
        ORDER BY Success_Claims DESC
        LIMIT 1
    """,

    "Claims Status Distribution": """
        SELECT Status, COUNT(*) as Count
        FROM claims
        GROUP BY Status
    """,

    # Insights
    "Avg Quantity per Receiver": """
        SELECT r.Name, AVG(f.Quantity) as Avg_Claimed
        FROM receivers r
        JOIN claims c ON r.Receiver_ID = c.Receiver_ID
        JOIN food_listings f ON c.Food_ID = f.Food_ID
        GROUP BY r.Name
    """,

    "Most Claimed Meal Type": """
        SELECT Meal_Type, COUNT(*) as Count
        FROM food_listings f
        JOIN claims c ON f.Food_ID = c.Food_ID
        GROUP BY Meal_Type
        ORDER BY Count DESC
        LIMIT 1
    """,

    "Total Food Donated by Provider": """
        SELECT p.Name, SUM(f.Quantity) as Total_Donated
        FROM providers p
        JOIN food_listings f ON p.Provider_ID = f.Provider_ID
        GROUP BY p.Name
        ORDER BY Total_Donated DESC
    """
}
