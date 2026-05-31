import firebase_admin
import json
import os

from firebase_admin import credentials
from firebase_admin import firestore

firebase_creds = json.loads(
    os.environ["FIREBASE_CREDENTIALS"]
)

cred = credentials.Certificate(
    firebase_creds
)

firebase_admin.initialize_app(cred)

db = firestore.client()