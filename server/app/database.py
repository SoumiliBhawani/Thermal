import psycopg2
def get_connection():
   conn = psycopg2.connect(
       host="postgres",
       database="thermal_db",
       user="thermal_user",
       password="thermal_pass"
   )
   return conn
