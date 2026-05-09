import mysql.connector as SQLC

# database connection
db_config = SQLC.connect(
  host="localhost",
  username = 'root',
  password = 'root', # your sql workbench password
  database = 'BANK1'
)

# step 2: cursor object creation
cursor = db_config.cursor()

print(db_config)
print(cursor)
#step 3: execute method
cursor.execute("USE BANK1;")
cursor.execute("CREATE TABLE IF NOT EXISTS ACCOUNTS(ACCOUNT INT,NAME VARCHAR(20),AMOUNT INT);")
print(cursor)