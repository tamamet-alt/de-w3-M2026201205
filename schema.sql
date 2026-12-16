-- Kinoteatr ulduz sxemi (DuckDB)
-- Grain: bir sətir = bir tamaşaçının bir tarixdə bir filialda bir filmə bilet satışı (event_id)

CREATE SEQUENCE IF NOT EXISTS seq_person_key START 1;
CREATE SEQUENCE IF NOT EXISTS seq_item_key START 1;
CREATE SEQUENCE IF NOT EXISTS seq_branch_key START 1;

CREATE TABLE dim_date (
    date_key    INTEGER PRIMARY KEY,            -- 20261206
    full_date   DATE NOT NULL UNIQUE,
    year        SMALLINT NOT NULL,
    quarter     SMALLINT NOT NULL CHECK (quarter BETWEEN 1 AND 4),
    month       SMALLINT NOT NULL CHECK (month BETWEEN 1 AND 12),
    month_name  VARCHAR NOT NULL,
    day_of_week SMALLINT NOT NULL CHECK (day_of_week BETWEEN 1 AND 7),
    is_weekend  BOOLEAN NOT NULL
);

CREATE TABLE dim_branch (
    branch_key  INTEGER PRIMARY KEY DEFAULT nextval('seq_branch_key'),
    branch_name VARCHAR NOT NULL UNIQUE
);

CREATE TABLE dim_item (
    item_key INTEGER PRIMARY KEY DEFAULT nextval('seq_item_key'),
    item_id  INTEGER NOT NULL UNIQUE,
    title    VARCHAR NOT NULL,
    category VARCHAR NOT NULL,
    price    DECIMAL(12,2) NOT NULL CHECK (price >= 0)
);

CREATE TABLE dim_person (
    person_key  INTEGER PRIMARY KEY DEFAULT nextval('seq_person_key'),
    person_id   INTEGER NOT NULL,
    name        VARCHAR NOT NULL,
    branch      VARCHAR NOT NULL,
    plan        VARCHAR NOT NULL CHECK (plan IN ('standart', 'premium')),
    valid_from  DATE NOT NULL,
    valid_to    DATE NOT NULL,
    is_current  BOOLEAN NOT NULL,
    CHECK (valid_to >= valid_from),
    UNIQUE (person_id, valid_from)
);

CREATE TABLE fact_ticket_sales (
    event_id     INTEGER PRIMARY KEY,
    date_key     INTEGER NOT NULL REFERENCES dim_date(date_key),
    person_key   INTEGER NOT NULL REFERENCES dim_person(person_key),
    item_key     INTEGER NOT NULL REFERENCES dim_item(item_key),
    branch_key   INTEGER NOT NULL REFERENCES dim_branch(branch_key),
    quantity     INTEGER NOT NULL CHECK (quantity BETWEEN 1 AND 4),
    unit_price   DECIMAL(12,2) NOT NULL CHECK (unit_price >= 0),
    amount       DECIMAL(12,2) NOT NULL CHECK (amount >= 0)
);