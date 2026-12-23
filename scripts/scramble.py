"""scramble.py - replaces personal fields consistently across extracts."""
import hashlib
import hmac

def token(value, key, prefix="X"):
    """Same input and key give the same token, so joins still work."""
    digest = hmac.new(key, value.encode(), hashlib.sha256).hexdigest()
    return f"{prefix}{digest[:10].upper()}"

def scramble(rows, fields, key):
    return [{k: (token(v, key) if k in fields and v else v) for k, v in r.items()}
            for r in rows]
