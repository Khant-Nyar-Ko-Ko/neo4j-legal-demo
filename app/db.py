import os
from neo4j import GraphDatabase
from dotenv import load_dotenv

load_dotenv()

NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USER = os.getenv("NEO4J_USER")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")

if not NEO4J_URI:
    raise RuntimeError("NEO4J_URI is not set. Create a .env with NEO4J_URI=bolt://host:7687 or set the environment variable.")

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))

def close_driver() -> None:
    """Close the Neo4j driver (call on application shutdown)."""
    try:
        driver.close()
    except Exception:
        pass

def close_driver():
    driver.close()