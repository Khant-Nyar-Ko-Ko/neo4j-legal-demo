CASE_EXISTS_QUERY = """
MATCH (c:Case {id:$id})
RETURN c.id AS id
"""

DIRECT_CITES_QUERY = """
MATCH (c:Case {id:$id})-[:CITES]->(r:Case)
OPTIONAL MATCH (r)-[:IN_COURT]->(ct:Court)
RETURN r {.id, .title, date:toString(r.date), court: ct.name} AS case
ORDER BY r.date DESC
LIMIT $limit
"""

RECOMMEND_2HOP_QUERY = """
MATCH (c:Case {id:$id})-[:CITES]->(:Case)-[:CITES]->(r:Case)
WHERE r.id <> $id
OPTIONAL MATCH (r)-[:IN_COURT]->(ct:Court)
RETURN r {.id, .title, date:toString(r.date), court: ct.name}, count(*) AS score
ORDER BY score DESC, r.date DESC
LIMIT $limit
"""

SHORTEST_PATH_TEMPLATE = """
MATCH p = shortestPath(
 (a:Case {{id:$a}})-[:CITES*..{max_hops}]->(b:Case {{id:$b}})
)
RETURN [n IN nodes(p) | n{{.id, .title}}] AS nodes,
[r IN relationships(p) | type(r)] AS relationships
"""

TOPIC_SIMILAR_CASES_QUERY = """
MATCH (c:Case {id:$id})-[:HAS_TOPIC]->(t:Topic)<-[:HAS_TOPIC]-(r:Case)
WHERE r.id <> $id
OPTIONAL MATCH (r)-[:IN_COURT]->(ct:Court)
RETURN r {.id, .title, date:toString(r.date), court: ct.name} AS case, count(t) AS sharedTopics, collect(t.name) AS topics
ORDER BY sharedTopics DESC, case.date DESC
LIMIT $limit
"""