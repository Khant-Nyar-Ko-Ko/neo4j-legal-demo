
from fastapi import FastAPI, HTTPException, HTTPException
from fastapi.params import Query
from pydantic import BaseModel

from neo4j.exceptions import ServiceUnavailable

from app.db import driver, close_driver
from app.queries import (
    CASE_EXISTS_QUERY,
    DIRECT_CITES_QUERY,
    RECOMMEND_2HOP_QUERY,
    SHORTEST_PATH_TEMPLATE,
    TOPIC_SIMILAR_CASES_QUERY
)

app = FastAPI(title="Neo4j Legal Demo")

class CaseItem(BaseModel):
    id: int
    title: str
    date: str | None = None
    court: str | None = None

def _case_must_exist(case_id: int) -> None:
    with driver.session() as session:
        r = session.run(CASE_EXISTS_QUERY, id=case_id).single()
        if not r:
            raise HTTPException(status_code=404, detail=f"Case {case_id} not found")
      
@app.on_event("shutdown")        
def shutdown_event():
    close_driver()

@app.get("/health")
def health():
    try:
        with driver.session() as session:
            session.run("RETURN 1").single()
        return {"ok": True}
    except ServiceUnavailable:
        raise HTTPException(status_code=503, detail="Database connection unavailable")
    
@app.get("/cases/{case_id}/cites", response_model=list[CaseItem])
def direct_citations(case_id: int, limit: int = Query(10, ge=1, le=50)):
    _case_must_exist(case_id)
    with driver.session() as session:
        results = session.run(DIRECT_CITES_QUERY, id=case_id, limit=limit)
        cases = [record["case"] for record in results]
    return cases
        
@app.get("/cases/{case_id}/recommendations", response_model=list[CaseItem])
def recommendations(case_id: int, limit: int = Query(10, ge=1, le=50)):
    _case_must_exist(case_id)
    with driver.session() as session:
        results = session.run(RECOMMEND_2HOP_QUERY, id=case_id, limit=limit)
        cases = [record["r"] for record in results]
    return cases

@app.get("/cases/path")
def shortest_path(a: int, b: int, max_hops: int = Query(10, ge=1, le=50)):
    _case_must_exist(a)
    _case_must_exist(b)
    with driver.session() as session:
        # Format the template with validated max_hops since shortestPath
        # does not support parameterized variable-length bounds
        query = SHORTEST_PATH_TEMPLATE.format(max_hops=max_hops)
        record = session.run(query, a=a, b=b).single()
        if not record:
            raise HTTPException(status_code=404, detail=f"No path found from case {a} to case {b} within {max_hops} hops")
        path = {
            "nodes": record["nodes"],
            "relationships": record["relationships"]
        }
    return path

@app.get("/cases/{case_id}/similar-topics")
def similar_topic_cases(case_id: int, limit: int = Query(10, ge=1, le=50)):
    _case_must_exist(case_id)
    with driver.session() as session:
        rows = session.run(TOPIC_SIMILAR_CASES_QUERY, id=case_id, limit=limit)
        return [
            {"case": row["case"], "sharedTopics": row["sharedTopics"], "topics": row["topics"]}
            for row in rows
        ]