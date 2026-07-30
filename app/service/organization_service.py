from sqlalchemy.ext.asyncio import AsyncSession

from app.models.organization_model import Organization
from app.repositories.organization_repository import OrganizationRepository
from app.schemas.organization_schema import (
    OrganizationCreate,
    OrganizationUpdate,
)


async def create_organization(org: OrganizationCreate, db: AsyncSession):
    organization = Organization(**org.model_dump())
    return await OrganizationRepository.create(db, organization)


async def delete_organization(org_id: int, db: AsyncSession):
    organization = await OrganizationRepository.get_by_id(db, org_id)

    if not organization:
        return False

    await OrganizationRepository.delete(db, organization)
    return True


async def get_organization(org_id: int, db: AsyncSession):
    return await OrganizationRepository.get_by_id(db, org_id)


async def update_organization(
    org_id: int,
    org: OrganizationUpdate,
    db: AsyncSession,
):
    organization = await OrganizationRepository.get_by_id(db, org_id)

    if not organization:
        return None

    return await OrganizationRepository.update(db, organization, org.model_dump())