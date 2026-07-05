from datetime import timedelta

from fastapi import HTTPException, status
import bcrypt

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.schemas.seller import SellerCreate
from app.database.models import Seller
from app.utils import generate_access_token


class SellerService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def add(self, credentials: SellerCreate) -> Seller:
        password_bytes = credentials.password.encode("utf-8")
        hashed_bytes = bcrypt.hashpw(password_bytes, bcrypt.gensalt())

        seller = Seller(
            **credentials.model_dump(exclude={"password"}),
            password_hash=hashed_bytes.decode("utf-8")
        )

        self.session.add(seller)
        await self.session.commit()
        await self.session.refresh(seller)

        return seller

    async def token(self, email, password) -> str:
        result = await self.session.execute(
            select(Seller).where(Seller.email == email)
        )
        seller = result.scalar()

        if seller is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
            )

        if not bcrypt.checkpw(
            password.encode("utf-8"),
            seller.password_hash.encode("utf-8"),
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
            )
        
        token = generate_access_token(data={
            "user": {
                "name": seller.name,
                "id": str(seller.id),
            }
        }, expiry=timedelta(days=1))
        
        return token