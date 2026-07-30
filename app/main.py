from fastapi import FastAPI

from app.api.v1.auth import router as auth_router
from app.api.v1.organizations import router as organization_router
from app.api.v1.workspaces import router as workspace_router

app = FastAPI(title="TenantCRM API")

app.include_router(auth_router)
app.include_router(organization_router)
app.include_router(workspace_router)


@app.get("/")
async def root():
    return {"message": "TenantCRM API"}

