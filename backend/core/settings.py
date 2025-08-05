# settings.py
# MongoDB config
from mongoengine import connect
connect('criminal_db', host='localhost', port=27017)
