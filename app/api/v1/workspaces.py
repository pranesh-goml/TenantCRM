from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import get_db
from app.models.user_model import User
from app.schemas.workspace_schema import (
    WorkspaceCreate,
    WorkspaceResponse,
    WorkspaceUpdate,
)
from app.service.workspace_service import (
    create_workspace,
    get_workspace_by_id,
    get_workspaces,
    update_workspace,
)
from app.utils.security import get_current_user

router = APIRouter(
    prefix="/workspaces",
    tags=["Workspaces"],
)


@router.post("/", response_model=WorkspaceResponse)
async def create(
    workspace_data: WorkspaceCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return await create_workspace(workspace_data, db)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=List[WorkspaceResponse])
async def list_all(
    organization_id: Optional[int] = Query(None, description="Filter workspaces by organization ID"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_workspaces(db, organization_id=organization_id)


@router.patch("/{workspace_id}", response_model=WorkspaceResponse)
async def update(
    workspace_id: int,
    workspace_data: WorkspaceUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    workspace = await update_workspace(workspace_id, workspace_data, db)

    if not workspace:
        raise HTTPException(status_code=404, detail="Workspace not found")

    return workspace

