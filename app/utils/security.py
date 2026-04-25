import hashlib
import time

def generate_integrity_hash(user_id, election_id, candidate_id):
    """
    Generates a unique SHA-256 hash representative of a blockchain transaction token,
    serving as proof of vote casting.
    """
    raw_data = f"{user_id}-{election_id}-{candidate_id}-{time.time()}"
    return hashlib.sha256(raw_data.encode('utf-8')).hexdigest()
