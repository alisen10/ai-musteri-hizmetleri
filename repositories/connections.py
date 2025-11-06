import psycopg2
from config import Config

def get_isp_managerdb_connection():
    return psycopg2.connect(**Config.ISP_DB)

def get_generaldb_connection():
    return psycopg2.connect(**Config.GENERAL_DB)

def get_modemdb_connection():
    return psycopg2.connect(**Config.MODEM_DB)

def get_supportdb_connection():
    return psycopg2.connect(**Config.SUPPORT_DB)
