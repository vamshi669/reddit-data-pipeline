import configparser
import os

from configupdater import Section 

parser = configparser.ConfigParser()
parser.read(os.path.join(os.path.dirname(__file__),'../config/config.conf'))

SECRET = parser.get('api_keys','reddit_secret_key')
CLIENT_ID = parser.get('api_keys','reddit_client_id')

DATABASE_USER = parser.get('database','database_username')
DATABASE_PASSWORD = parser.get('database','database_password')
DATABASE_PORT = parser.get('database','database_port')
DATABASE_USER = parser.get('database','database_user')
DATABASE_PASSWORD= parser.get('database','database_password')

INPUT_PATH= parser.get('file_paths','input_path')
OUTPUT_PATH= parser.get('file_paths','output_path')