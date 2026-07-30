from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.workspace_model import Workspace
from app.repositories.organization_repository import OrganizationRepository
from app.repositories.workspace_repository import WorkspaceRepository
from app.schemas.workspace_schema import WorkspaceCreate, WorkspaceUpdate


async def create_workspace(data: WorkspaceCreate, db: AsyncSession):
    # Verify organization exists
    org = await OrganizationRepository.get_by_id(db, data.organization_id)
    if not org:
        raise ValueError("Organization not found")

    workspace = Workspace(
        name=data.name,
        organization_id=data.organization_id,
        description=data.description
    )

    return await WorkspaceRepository.create(db, workspace)


async def get_workspaces(db: AsyncSession, organization_id: Optional[int] = None):
    return await WorkspaceRepository.get_all(db, organization_id=organization_id)


async def get_workspace_by_id(workspace_id: int, db: AsyncSession):
    return await WorkspaceRepository.get_by_id(db, workspace_id)


async def update_workspace(workspace_id: int, data: WorkspaceUpdate, db: AsyncSession):
    workspace = await WorkspaceRepository.get_by_id(db, workspace_id)
    if not workspace:
        return None

    update_data = data.model_dump(exclude_unset=True)
    return await WorkspaceRepository.update(db, workspace, update_data)

