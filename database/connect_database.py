from dotenv import load_dotenv
import os
import psycopg2

load_dotenv() 
DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT")


def execute_query(sql_query, params=None):
    try:
        with psycopg2.connect(
            host=DB_HOST,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            port=DB_PORT
        ) as conn:
            with conn.cursor() as cur:
                if params:
                    cur.execute(sql_query, params)
                else:
                    cur.execute(sql_query)
                conn.commit()
    except psycopg2.Error as e:
        print(f"Error: {e}")

def fetchall_query(sql_query, params=None):
    try:
        with psycopg2.connect(
            host=DB_HOST,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            port=DB_PORT
        ) as conn:
            with conn.cursor() as cur:
               cur.execute(sql_query,params)  
               result = cur.fetchall() 
               return result
                
    except psycopg2.Error as e:
        print(f"Error: {e}")
        return None  

def fetchone_query(sql_query,params=None):
    try:
        with psycopg2.connect(
            host=DB_HOST,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            port=DB_PORT
        ) as conn:
            with conn.cursor() as cur:
               cur.execute(sql_query,params)
               result = cur.fetchone() 
               return result
                
    except psycopg2.Error as e:
        print(f"Error: {e}")
        return None






