from elasticsearch import Elasticsearch

# Connect to Elasticsearch
es = Elasticsearch(
    "https://localhost:9200",
    basic_auth=("elastic", "QFCPz*1MgfX51nHDWOeG"),
    verify_certs=False
)

# ---------------------------
# 1. Show all indices
# ---------------------------
print("\n=== ALL INDICES ===")
print(es.cat.indices(v=True))

# ---------------------------
# 2. Check tc_index exists
# ---------------------------
print("\n=== CHECK INDEX ===")
if es.indices.exists(index="tc_index"):
    print("tc_index EXISTS")
else:
    print("tc_index NOT FOUND")

# ---------------------------
# 3. Get all data from tc_index
# ---------------------------
print("\n=== ALL DOCUMENTS IN tc_index ===")

res = es.search(
    index="tc_index",
    size=100,  # adjust if needed
    query={
        "match_all": {}
    }
)

for hit in res["hits"]["hits"]:
    print(hit["_source"])

# ---------------------------
# 4. Optional: search by field
# ---------------------------
print("\n=== SEARCH EXAMPLE (name field) ===")

res = es.search(
    index="tc_index",
    query={
        "match": {
            "name": "ali"
        }
    }
)

for hit in res["hits"]["hits"]:
    print(hit["_source"])