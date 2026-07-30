from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.workspace_model import Workspace


class WorkspaceRepository:
    @staticmethod
    async def create(db: AsyncSession, workspace: Workspace) -> Workspace:
        db.add(workspace)
        await db.flush()
        await db.refresh(workspace)
        return workspace

    @staticmethod
    async def get_all(db: AsyncSession, organization_id: Optional[int] = None) -> List[Workspace]:
        query = select(Workspace)
        if organization_id is not None:
            query = query.where(Workspace.organization_id == organization_id)
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def get_by_id(db: AsyncSession, workspace_id: int) -> Optional[Workspace]:
        result = await db.execute(select(Workspace).where(Workspace.id == workspace_id))
        return result.scalars().first()

    @staticmethod
    async def update(db: AsyncSession, workspace: Workspace, update_data: dict) -> Workspace:
        for key, value in update_data.items():
            setattr(workspace, key, value)
        await db.flush()
        await db.refresh(workspace)
        return workspace
