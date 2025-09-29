from app.db import Base, engine
from app.models import ApplicationGroup

print("Creating database tables...")
Base.metadata.create_all(bind=engine)
print("Tables created.")
