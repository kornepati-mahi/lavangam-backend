#!/usr/bin/env python3
"""
Database connection test script for AWS Elastic Beanstalk
"""
import os

def test_database_connection():
    """Test database connection with environment variables"""
    try:
        # Get database configuration from environment variables
        db_config = {
            'host': os.getenv('DB_HOST', '127.0.0.1'),
            'port': int(os.getenv('DB_PORT', 3307)),
            'database': os.getenv('DB_NAME', 'toolinformation'),
            'user': os.getenv('DB_USER', 'root'),
            'password': os.getenv('DB_PASSWORD', 'thanuja')
        }
        
        print(f"Attempting to connect to database with config: {db_config}")
        
        # Try mysql-connector-python first
        try:
            import mysql.connector
            from mysql.connector import Error
            
            connection = mysql.connector.connect(**db_config)
            
            if connection.is_connected():
                db_info = connection.get_server_info()
                print(f"Successfully connected using mysql-connector-python to MySQL/MariaDB Server version {db_info}")
                
                cursor = connection.cursor()
                cursor.execute("SELECT DATABASE();")
                record = cursor.fetchone()
                print(f"You're connected to database: {record[0]}")
                
                # Test query to list tables
                cursor.execute("SHOW TABLES;")
                tables = cursor.fetchall()
                print(f"Available tables: {[table[0] for table in tables]}")
                
                cursor.close()
                connection.close()
                print("Database connection test completed successfully!")
                return True
                
        except ImportError:
            print("mysql-connector-python not available, trying PyMySQL...")
            
        # Fallback to PyMySQL
        try:
            import pymysql
            
            # PyMySQL uses different parameter names
            pymysql_config = {
                'host': db_config['host'],
                'port': db_config['port'],
                'db': db_config['database'],
                'user': db_config['user'],
                'password': db_config['password'],
                'charset': 'utf8mb4'
            }
            
            connection = pymysql.connect(**pymysql_config)
            
            with connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT VERSION()")
                    version = cursor.fetchone()
                    print(f"Successfully connected using PyMySQL to MySQL/MariaDB Server version {version[0]}")
                    
                    cursor.execute("SELECT DATABASE()")
                    record = cursor.fetchone()
                    print(f"You're connected to database: {record[0]}")
                    
                    # Test query to list tables
                    cursor.execute("SHOW TABLES")
                    tables = cursor.fetchall()
                    print(f"Available tables: {[table[0] for table in tables]}")
                    
            print("Database connection test completed successfully!")
            return True
            
        except ImportError:
            print("Neither mysql-connector-python nor PyMySQL available")
            return False
            
    except Exception as e:
        print(f"Error while connecting to MySQL/MariaDB: {e}")
        return False

if __name__ == "__main__":
    test_database_connection() 