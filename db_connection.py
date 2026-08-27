from sqlalchemy import create_engine

# Database Connection Configuration
# Target Database: cleaned_data
DATABASE_URL = "postgresql://postgres:admin@localhost:5432/cleaned_data"

# Initialize SQLAlchemy Database Engine
engine = create_engine(DATABASE_URL)