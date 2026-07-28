from pydantic import BaseModel


class OrganizationCreate(BaseModel):
    name: str
    industry: str
    subscription_plan: str


class OrganizationUpdate(BaseModel):
    name: str
    industry: str
    subscription_plan: str


class OrganizationResponse(BaseModel):
    id: int
    name: str
    industry: str
    subscription_plan: str

    class Config:
        from_attributes = True