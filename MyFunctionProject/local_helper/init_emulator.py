from azure.cosmos import CosmosClient, PartitionKey

# Use the same connection string as in local.settings.json
endpoint = "https://localhost:8081/"
key = "C2y6yDjf5/R+ob0N8A7Cgv30VRDJIWEHLM+4QDU5DE2nQ9nDuVTqobD4b8mGGyPMbIZnqyMsEcaGQy67XIw/Jw=="  # your emulator key

client = CosmosClient(endpoint, key)

# Create database if not exists
db = client.create_database_if_not_exists(id="TextAnalysisDB")

# Create container if not exists
container = db.create_container_if_not_exists(
    id="analysis_results",
    partition_key=PartitionKey(path="/id"),
    offer_throughput=400
)

print("Cosmos DB Emulator is ready.")
