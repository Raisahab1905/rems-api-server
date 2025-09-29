from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import alerts, nodes, red, vm, getApplicationGroup,getService

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(alerts.router)
app.include_router(nodes.router)
app.include_router(red.router)
app.include_router(vm.router)
app.include_router(getApplicationGroup.router)
app.include_router(getService.router)
