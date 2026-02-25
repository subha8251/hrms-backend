from mongoengine import connect
from .config import MONGODB_URL

connect(host=MONGODB_URL)