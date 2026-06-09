from psycopg2 import OperationalError,connect


class DB:

    def __init__(self):
        
        self.__cred = {
        'dbname': "sqldbname",
        'host': "172.17.0.3",
        'port': "5432",
        'user': "sqluser",
        'password': "sqlpassword",
        } 
    

    def connect_db(self):
        return connect(**self.__cred)
    
    def connect(self):
        if(self.ping_db()):
            return self.connect_db()
    
    def db_name(self):
        return self.__cred['dbname']
    
    def ping_db(self):
        """
        Try to connect to PostgreSQL and return True if reachable, False otherwise.
        """
        try:
            # Attempt connection
            conn = self.connect_db()

            # connection successful
            conn.close()
            return True
        
        except OperationalError as e:

            # Connection Failed
            print(f"Could not connect to database '{self.db_name()}': {e}")
            return False





def ping_postgres(dbcredt:dict) -> bool:
    """
    Try to connect to PostgreSQL and return True if reachable, False otherwise.
    """
    try:
        # Attempt connection
        conn =connect(**dbcredt)

        # Connection successful
        conn.close()
        return True

    except OperationalError as e:
        # Connection failed
        print(f"Could not connect to database '{dbcredt['NAME']}': {e}")
        return False

