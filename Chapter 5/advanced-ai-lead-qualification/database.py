import psycopg2
from dotenv import load_dotenv
import os
from psycopg2.extras import RealDictCursor

load_dotenv()

required_credentials = ['DB_HOST', 'DB_NAME', 'DB_USER', 'DB_PASS']

credentials = {
	'DB_HOST': os.getenv('DB_HOST'), 
    'DB_NAME': os.getenv('DB_NAME'), 
    'DB_USER': os.getenv('DB_USER'), 
    'DB_PASS': os.getenv('DB_PASS')
}

class DatabaseConnectionError(Exception):
	pass

def connect():
	missing = []

	for credential in required_credentials:
		if (not credentials[credential]):
			missing.append(credential)

	if (missing):
		raise DatabaseConnectionError(f'Credentials were missing: {', '.join(missing)}')
	
	try:
		print('Trying to connect to database...')

		conn = psycopg2.connect(
			host=credentials['DB_HOST'],
			dbname=credentials['DB_NAME'],
			user=credentials['DB_USER'],
			password=credentials['DB_PASS'],
			connect_timeout=5
		)

		cursor = conn.cursor(cursor_factory=RealDictCursor)
		return conn, cursor
	
	except psycopg2.OperationalError as e:
		raise DatabaseConnectionError('Connection could not be established.') from e
	

def disconnect(connection, cursor):
	if (cursor is not None):
		cursor.close()

	if (connection is not None):
		connection.close()