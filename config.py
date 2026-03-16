# config.py
import os

class Config:
    # Menggunakan PostgreSQL dengan user 'postgres' dan password 'admin'
    # Alamat host: 127.0.0.1 (localhost) dan Port: 5432 (default Postgres)
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:admin@127.0.0.1:5432/dss_db'
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Secret key untuk mengamankan session login
    SECRET_KEY = os.urandom(24) 

    # Data login untuk halaman Admin Dashboard
    ADMIN_USERNAME = 'postgres'
    ADMIN_PASSWORD = 'admin'