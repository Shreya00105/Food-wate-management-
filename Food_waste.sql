CREATE database food_waste;
USE food_waste;

CREATE TABLE providers (
  provider_id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  type TEXT,
  address TEXT,
  city TEXT,
  contact TEXT
);

CREATE TABLE receivers (
  receiver_id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  type TEXT,
  city TEXT,
  contact TEXT
);

CREATE TABLE food_listings (
  food_id INTEGER PRIMARY KEY,
  food_name TEXT NOT NULL,
  quantity INTEGER NOT NULL,
  expiry_date DATE,
  provider_id INTEGER REFERENCES providers(provider_id),
  provider_type TEXT,
  location TEXT,
  food_type TEXT,
  meal_type TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  is_available BOOLEAN DEFAULT 1
);

CREATE TABLE claims (
  claim_id INTEGER PRIMARY KEY,
  food_id INTEGER REFERENCES food_listings(food_id),
  receiver_id INTEGER REFERENCES receivers(receiver_id),
  quantity_claimed INTEGER DEFAULT 1,
  status TEXT DEFAULT 'Pending',
  timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_providers_city ON providers(city);
CREATE INDEX idx_food_location ON food_listings(location);
CREATE INDEX idx_food_expiry ON food_listings(expiry_date);
CREATE INDEX idx_claims_status ON claims(status);

-- 1.Providers & receivers per city (combined)
SELECT city,
       SUM(provider_count) AS providers,
       SUM(receiver_count) AS receivers
FROM (
  SELECT city, COUNT(*) AS provider_count, 0 AS receiver_count FROM providers GROUP BY city
  UNION ALL
  SELECT city, 0 AS provider_count, COUNT(*) AS receiver_count FROM receivers GROUP BY city
) t
GROUP BY city;

-- 2.Which provider type contributes the most (by total quantity donated)
SELECT p.type AS provider_type, SUM(f.quantity) AS total_quantity
FROM providers p
JOIN food_listings f ON p.provider_id = f.provider_id
GROUP BY p.type
ORDER BY total_quantity DESC
LIMIT 1;
 
-- 3.Contact info of providers in a city (parameterized)
SELECT name, address, contact FROM providers WHERE city = city;

-- 4.Receivers who claimed the most (by number of claims)
SELECT r.receiver_id, r.name, COUNT(c.claim_id) AS claims_count
FROM receivers r
JOIN claims c ON r.receiver_id = c.receiver_id
GROUP BY r.receiver_id, r.name
ORDER BY claims_count DESC
LIMIT 10;


-- 5. Total quantity of food currently available
SELECT SUM(quantity) AS total_available
FROM food_listings
WHERE is_available = 1;


-- 6. City with the highest number of food listings
SELECT location AS city, COUNT(*) AS listing_count
FROM food_listings
GROUP BY location
ORDER BY listing_count DESC
LIMIT 1;


-- 7.Most commonly available food types (by count & quantity)
SELECT food_type, COUNT(*) AS count_listings, SUM(quantity) AS total_quantity
FROM food_listings
GROUP BY food_type
ORDER BY count_listings DESC;


-- 8. Claims per food item
SELECT f.food_id, f.food_name, COUNT(c.claim_id) AS claims_count
FROM food_listings f
LEFT JOIN claims c ON f.food_id = c.food_id
GROUP BY f.food_id, f.food_name
ORDER BY claims_count DESC;


-- 9. Provider with highest number of successful (Completed) claims
SELECT p.provider_id, p.name, COUNT(c.claim_id) AS successful_claims
FROM providers p
JOIN food_listings f ON p.provider_id = f.provider_id
JOIN claims c ON f.food_id = c.food_id
WHERE c.status = 'Completed'
GROUP BY p.provider_id, p.name
ORDER BY successful_claims DESC
LIMIT 1;


-- 10. Percentage of claims by status (Completed / Pending / Cancelled)
SELECT status,
       COUNT(*) * 100.0 / (SELECT COUNT(*) FROM claims) AS pct
FROM claims
GROUP BY status;


-- 11. Average quantity of food claimed per receiver
SELECT AVG(total_claimed) AS avg_quantity_per_receiver
FROM (
  SELECT receiver_id, SUM(quantity_claimed) AS total_claimed
  FROM claims
  GROUP BY receiver_id
) t;

-- 12. Which meal type is claimed the most
SELECT f.meal_type, COUNT(c.claim_id) AS claims_count
FROM claims c
JOIN food_listings f ON c.food_id = f.food_id
GROUP BY f.meal_type
ORDER BY claims_count DESC;

-- 13. Total quantity donated by each provider

SELECT p.provider_id, p.name, SUM(f.quantity) AS total_donated
FROM providers p
JOIN food_listings f ON p.provider_id = f.provider_id
GROUP BY p.provider_id, p.name
ORDER BY total_donated DESC;


-- 14. Top 5 food items by number of claims

SELECT f.food_id, f.food_name, COUNT(c.claim_id) AS claims_count
FROM food_listings f
JOIN claims c ON f.food_id = c.food_id
GROUP BY f.food_id, f.food_name
ORDER BY claims_count DESC
LIMIT 5;


-- 15. Food items nearing expiry (e.g., within next 2 days)
-- Postgres:

SELECT * FROM food_listings
WHERE expiry_date BETWEEN CURRENT_DATE AND CURRENT_DATE + INTERVAL '2 days'
ORDER BY expiry_date;