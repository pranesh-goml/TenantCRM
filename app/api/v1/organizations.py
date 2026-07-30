from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import get_db
from app.schemas.organization_schema import (
    OrganizationCreate,
    OrganizationUpdate,
    OrganizationResponse,
)
from app.service.organization_service import (
    create_organization,
    get_organization,
    update_organization,
    delete_organization,
)

from app.models.user_model import User
from app.utils.security import get_current_user

router = APIRouter(
    prefix="/organizations",
    tags=["Organizations"],
)


@router.post("/", response_model=OrganizationResponse)
async def create(
    org: OrganizationCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await create_organization(org, db)


@router.get("/{org_id}", response_model=OrganizationResponse)
async def get(
    org_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    organization = await get_organization(org_id, db)

    if not organization:
        raise HTTPException(status_code=404, detail="Organization not found")

    return organization


@router.patch("/{org_id}", response_model=OrganizationResponse)
async def update(
    org_id: int,
    org: OrganizationUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    organization = await update_organization(org_id, org, db)

    if not organization:
        raise HTTPException(status_code=404, detail="Organization not found")

    return organization


@router.delete("/{org_id}")
async def delete(
    org_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    success = await delete_organization(org_id, db)

    if not success:
        raise HTTPException(status_code=404, detail="Organization not found")

    return {"message": "Organization deleted successfully"}