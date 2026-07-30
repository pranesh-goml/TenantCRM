from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.organization_model import Organization


class OrganizationRepository:
    @staticmethod
    async def create(db: AsyncSession, organization: Organization) -> Organization:
        db.add(organization)
        await db.flush()
        await db.refresh(organization)
        return organization

    @staticmethod
    async def get_by_id(db: AsyncSession, org_id: int) -> Optional[Organization]:
        result = await db.execute(select(Organization).where(Organization.id == org_id))
        return result.scalars().first()

    @staticmethod
    async def update(db: AsyncSession, organization: Organization, update_data: dict) -> Organization:
        for key, value in update_data.items():
            setattr(organization, key, value)
        await db.flush()
        await db.refresh(organization)
        return organization

    @staticmethod
    async def delete(db: AsyncSession, organization: Organization) -> None:
        await db.delete(organization)
        await db.flush()
