from datetime import datetime
import jwt
from typing import Optional, Dict, Any

def create_access_token(data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    pass