from sqlalchemy.orm import Session

from app.models.organization_model import Organization
from app.schemas.organization_schema import (
    OrganizationCreate,
    OrganizationUpdate,
)


def create_organization(org: OrganizationCreate, db: Session):
    organization = Organization(**org.model_dump())

    db.add(organization)
    db.commit()
    db.refresh(organization)

    return organization


def delete_organization(org_id: int, db: Session):
    organization = get_organization(org_id, db)

    if not organization:
        return False

    db.delete(organization)
    db.commit()

    return True


def get_organization(org_id: int, db: Session):
    return db.query(Organization).filter(Organization.id == org_id).first()


def update_organization(
    org_id: int,
    org: OrganizationUpdate,
    db: Session,
):
    organization = get_organization(org_id, db)

    if not organization:
        return None

    for key, value in org.model_dump().items():
        setattr(organization, key, value)

    db.commit()
    db.refresh(organization)

    return organization