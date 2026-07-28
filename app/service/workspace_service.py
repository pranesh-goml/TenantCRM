from typing import Optional
from sqlalchemy.orm import Session

from app.models.organization_model import Organization
from app.models.workspace_model import Workspace
from app.schemas.workspace_schema import WorkspaceCreate, WorkspaceUpdate


def create_workspace(data: WorkspaceCreate, db: Session):
    # Verify organization exists
    org = db.query(Organization).filter(Organization.id == data.organization_id).first()
    if not org:
        raise ValueError("Organization not found")

    workspace = Workspace(
        name=data.name,
        organization_id=data.organization_id,
        description=data.description
    )

    db.add(workspace)
    db.commit()
    db.refresh(workspace)

    return workspace


def get_workspaces(db: Session, organization_id: Optional[int] = None):
    query = db.query(Workspace)
    if organization_id is not None:
        query = query.filter(Workspace.organization_id == organization_id)
    return query.all()


def get_workspace_by_id(workspace_id: int, db: Session):
    return db.query(Workspace).filter(Workspace.id == workspace_id).first()


def update_workspace(workspace_id: int, data: WorkspaceUpdate, db: Session):
    workspace = get_workspace_by_id(workspace_id, db)
    if not workspace:
        return None

    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(workspace, key, value)

    db.commit()
    db.refresh(workspace)

    return workspace
