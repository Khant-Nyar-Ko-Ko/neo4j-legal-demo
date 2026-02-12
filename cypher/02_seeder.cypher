MERGE (sc:Court {name: "Supreme Court"})
MERGE (ac:Court {name: "Appeal Court"})
MERGE (dc:Court {name: "District Court"});

MERGE (t1:Topic {name: "Contract"})
MERGE (t2:Topic {name: "Tort"})
MERGE (t3:Topic {name: "Property"})
MERGE (t4:Topic {name: "Employment"})
MERGE (t5:Topic {name: "Evidence"});

MERGE (c101:Case {id: 101, title: "Alpha v Beta", date: date("2023-01-10")})
MERGE (c102:Case {id: 102, title: "Gamma v Delta", date: date("2023-03-05")})
MERGE (c103:Case {id: 103, title: "Omega v Sigma", date: date("2023-06-15")})
MERGE (c104:Case {id: 104, title: "Cedar v Pine", date: date("2023-08-01")})
MERGE (c105:Case {id: 105, title: "Union v Factory", date: date("2023-09-20")})
MERGE
  (c106:Case {id: 106, title: "Landlord v Tenant", date: date("2023-11-02")})
MERGE (c107:Case {id: 107, title: "State v Witness", date: date("2024-01-12")})
MERGE (c108:Case {id: 108, title: "Buyer v Seller", date: date("2024-02-10")});

MERGE (c101)-[:IN_COURT]->(dc)
MERGE (c102)-[:IN_COURT]->(dc)
MERGE (c103)-[:IN_COURT]->(ac)
MERGE (c104)-[:IN_COURT]->(dc)
MERGE (c105)-[:IN_COURT]->(ac)
MERGE (c106)-[:IN_COURT]->(dc)
MERGE (c107)-[:IN_COURT]->(sc)
MERGE (c108)-[:IN_COURT]->(ac);

MERGE (c101)-[:HAS_TOPIC]->(t1)
MERGE (c101)-[:HAS_TOPIC]->(t5)

MERGE (c102)-[:HAS_TOPIC]->(t2)
MERGE (c102)-[:HAS_TOPIC]->(t5)

MERGE (c103)-[:HAS_TOPIC]->(t1)
MERGE (c103)-[:HAS_TOPIC]->(t4)

MERGE (c104)-[:HAS_TOPIC]->(t3)
MERGE (c104)-[:HAS_TOPIC]->(t1)

MERGE (c105)-[:HAS_TOPIC]->(t4)
MERGE (c105)-[:HAS_TOPIC]->(t1)

MERGE (c106)-[:HAS_TOPIC]->(t3)

MERGE (c107)-[:HAS_TOPIC]->(t5)
MERGE (c107)-[:HAS_TOPIC]->(t2)

MERGE (c108)-[:HAS_TOPIC]->(t1)
MERGE (c108)-[:HAS_TOPIC]->(t3);

MERGE (c103)-[:CITES]->(c101)
MERGE (c103)-[:CITES]->(c102)

MERGE (c105)-[:CITES]->(c101)
MERGE (c105)-[:CITES]->(c103)

MERGE (c107)-[:CITES]->(c103)
MERGE (c107)-[:CITES]->(c105)

MERGE (c108)-[:CITES]->(c104)
MERGE (c108)-[:CITES]->(c101)

MERGE (c104)-[:CITES]->(c102)
MERGE (c106)-[:CITES]->(c104)