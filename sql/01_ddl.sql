-- Staging table: import data/processed/transaction_items.csv into this
CREATE TABLE stg_items (
  transaction_id NUMBER,
  item           VARCHAR2(100)
);

-- Star schema
CREATE TABLE dim_item (
  item_id   NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  item_name VARCHAR2(100) NOT NULL UNIQUE
);

CREATE TABLE dim_transaction (
  transaction_id NUMBER PRIMARY KEY
);

CREATE TABLE fact_basket_item (
  transaction_id NUMBER NOT NULL REFERENCES dim_transaction,
  item_id        NUMBER NOT NULL REFERENCES dim_item,
  CONSTRAINT pk_basket_item PRIMARY KEY (transaction_id, item_id)
);

CREATE INDEX ix_fact_item ON fact_basket_item (item_id, transaction_id);
