
from database.connection import DatabaseConfig

# table creation function
def createTables():
    db_config = DatabaseConfig()
    # cursor object creation
    cursor = db_config.cursor()

    # table query
    
    user_table_query = """CREATE TABLE IF NOT EXISTS USERS (
                                                             ACCOUNT INT UNSIGNED AUTO_INCREMENT NOT NULL, 
                                                             PASSWORD VARCHAR(30) NOT NULL,
                                                             USERNAME VARCHAR(20) NOT NULL,
                                                             EMAIL VARCHAR(20) NOT NULL UNIQUE,
                                                             BALANCE INT UNSIGNED NOT NULL,
                                                             CREATEDAT TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                                                             PRIMARY KEY(ACCOUNT)
                                                             );"""


    transaction_table_query ="""CREATE TABLE IF NOT EXISTS TRANSACTIONS (TRANSACTIONID INT UNSIGNED NOT NULL AUTO_INCREMENT,
                                                                         ACCOUNT INT UNSIGNED NOT NULL,
                                                                         TRANSACTIONTYPE ENUM('DEBIT','CREDIT'),
                                                                         AMOUNT INT NOT NULL, 
                                                                         CREATEDAT TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                                                                         PRIMARY KEY(TRANSACTIONID),
                                                                         FOREIGN KEY(ACCOUNT) REFERENCES USERS(ACCOUNT)
                                                                         );"""
    cursor.execute(user_table_query)
    cursor.execute(transaction_table_query)

    db_config.commit()
    cursor.close()
    db_config.close()