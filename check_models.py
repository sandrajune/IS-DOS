# check_models.py
import sys
import os

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from models import Base
from models.user import User
from models.plant import Plant
from models.use import TraditionalUse
from models.contribution import Contribution

# Print all tables known to SQLAlchemy
print("Tables detected in metadata:")
for table in Base.metadata.tables:
    print(f" - {table}")
