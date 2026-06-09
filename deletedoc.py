import firebase_admin

key = {
  "type": "service_account",
  "project_id": "smart-planter-a00a0",
  "private_key_id": "3aebe25d44bab594e280694b92d931e562bdb11d",
  "private_key": "-----BEGIN PRIVATE KEY-----\nMIIEvAIBADANBgkqhkiG9w0BAQEFAASCBKYwggSiAgEAAoIBAQDPthFSA2IY5+0G\nrYXA8lCs45bjEIaIoeQxQ+M+ztA/Ru+FHiGXKboWt37Gt4o4jhZSvKSIW138troq\n1qL/yWkNkqHAbcvj/jfyx1mbF/AmvNNCjnSnrtDNDO9sDHJW4RPs/8yHYIVE3oQX\n8jhkTk+tE38trVFZDp0Nb9IhrGtDd0sUXz5v1/8VVfAMga+pfjTyh9owqVUbOEhb\nhOc0fwwwUtMJthOPblEXjcfjWx+nlAG5dQ8dVtx+JBiyg+kh0RzF/y8TZLX1mdhc\nJDqglb6Agm2dBxTMK5sNPIrVfp6eWxsdYk4sPrP4EjDnfozm0yTn/RsO01fOYSDb\nAem5sDq3AgMBAAECggEAChurOk/PPJs/LF9SAYKpTQIvi+UR4i215ahCM4KSagOB\nN3vj/y+49LV0T9mLU/ClaUK943B5OyM6g+HGTk1WaLv7vCbiHVPE4QwB5WuXGvay\nDzlqHhjo5CzerLLqw4vLhPHD2cvnYGOCj4nD/cZwpGF50HBW45vm8uO/5ZydUbIy\nsLt8NAGKiliVrnz796X7mlSf29G7UslCC7NLFKHJ7Jwg18VoE1qyPckb7LNdUGwP\naxNIFowBxBs23qbIhQt2UQU03pu5Mqfnj0S4+8twOELgHPqwCfzSpP99HFZGUWp0\nduba38m4l4Z2OWuxU5V2JHhd/zV8CDxtnwUPUoQlBQKBgQD2dmauPmmbDlPZZGKs\nqURI0NUvaMBnLEc+/N91P1tffqxDsfRWmvxjFYk8WsJMoJsY329giGuW86EeyHyq\neevOCGX/2kzQW0BHgg+sLpuSWVhguQHpugq9OKSaH2sCGESae6KEmVk5jyUV1aCf\nR1O0Zo4aoWaZ+8DIJUN4V+lW2wKBgQDXv8YgtYJhwb4XRucdyrce9N2m1hHrSHdl\nMznYza6O+H3FdbWAXxV4CfPGstnjgeW6724GmgxwAIH7mkDZAG7oIorE4duz/6wn\nGbXiOl2TYNA7aO20TsQlWx7lFAo7Ta96xIck1/Ohj6KlEZGMjmz5wxOJ2U6W4gZn\nN/cBMVZsVQKBgBL65Udv6QQW42AveeXgFzEgW/qNr5uCbm4sXS0TVv8Qq0V/U9jD\nkMI0q1/pgWMTTz5oHpSpjNeQJY1QVUFvqDgyr2A3uIinLlkTbA+Pe02W8dZpCPut\n5xvRW+O+nagIpGfdM5PQl212V53J2NfLT2fqKfFlEpizKZKARCTlaEPXAoGAPWwp\nmfJS9kXUOohDECZAUB3iZLcZTuTIqRUWaPTVt3pjRC4oyC1JzWz37B/LDIxUvQ2h\nQ1vkIpbiaqEVyTHoYUpEO50ZkXs+pbsaHxgCwAyV+/P5iJXMHd59QzabWxrY1JjS\n6NhaUiq0YU5JI70ApXK2Q06Mo0QiEozKU5qaQikCgYB5ZMRyoI4zAopSlDyG003U\nitO/DaE1ofjr0A0GQZQPxrkEPHj9evPNUISeyHeBe5Gm71Ownl13h1KiZlU+Kt+B\n85BmLSKz39CWcC/8FOXaLTBRkF+VW7rDQiaz4PFhuFb442XOkt8CCcKP3c99BdUl\nOG+GkY5MSjH2nHxNtqowGQ==\n-----END PRIVATE KEY-----\n",
  "client_email": "firebase-adminsdk-fbsvc@smart-planter-a00a0.iam.gserviceaccount.com",
  "client_id": "113907045521129032978",
  "auth_uri": "https://accounts.google.com/o/oauth2/auth",
  "token_uri": "https://oauth2.googleapis.com/token",
  "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
  "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/firebase-adminsdk-fbsvc%40smart-planter-a00a0.iam.gserviceaccount.com",
  "universe_domain": "googleapis.com"
}


from firebase_admin import (

    credentials,

    firestore

)

cred = credentials.Certificate(
    key
)

firebase_admin.initialize_app(
    cred
)

db = firestore.client()

docs = db.collection(
    "sensor_readings"
).stream()

count = 0

for doc in docs:

    doc.reference.delete()

    count += 1

print(
    f"Deleted {count} documents"
)