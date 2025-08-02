import firebase_admin
from firebase_admin import credentials, db, firestore

# Firebase setup
SERVICE_ACCOUNT_PATH = "serviceKey.json"
REALTIME_DB_URL = "YOUR_REAL_TIME_DB_URL"

# Initialize Firebase
cred = credentials.Certificate(SERVICE_ACCOUNT_PATH)
firebase_admin.initialize_app(cred, {'databaseURL': REALTIME_DB_URL})

fs_client = firestore.client()

def copy_rtdb_collection_to_firestore(rtdb_collection_name):
    # Get data from RTDB under 'rooms'
    data = db.reference(rtdb_collection_name).get()

    if not data:
        print(f"⚠️ No data found at RTDB path: {rtdb_collection_name}")
        return

    print(f"🔄 Copying '{rtdb_collection_name}' from RTDB to Firestore...")

    # Iterate over each document in the RTDB collection
    for doc_id, doc_data in data.items():
        try:
            fs_client.collection(rtdb_collection_name).document(doc_id).set(doc_data)
            print(f"✅ Copied doc '{doc_id}' to Firestore collection '{rtdb_collection_name}'")
        except Exception as e:
            print(f"❌ Failed to copy doc '{doc_id}': {e}")

    print(f"✅ Done copying collection '{rtdb_collection_name}'.")

if __name__ == "__main__":
    # Example: copying 'rooms' collection
    copy_rtdb_collection_to_firestore("chats")
