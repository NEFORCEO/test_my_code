import string
import secrets

from sqlalchemy import select

from db.engine import async_session
from db.models import Register



async def generate_token():
    token = None
    
    while token is None:
        token_id = secrets.randbelow(10**4)
        alphabet = string.ascii_letters + string.digits + "_-"
        secret = ''.join(secrets.choice(alphabet) for _ in range(10))
        token_code = f"{token_id}:{secret}"
        async with async_session() as db:
            tokens = await db.execute(select(Register).where(Register.token == token))
            result = tokens.scalar_one_or_none()
            if not result:
                token = token_code
               
    return token
                 
            

    