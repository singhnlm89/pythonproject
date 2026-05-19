# # Creating List
# tables = ["customer", "Orders", "products"]
# numbers = [1,4,20,33,12,-2,-10]
# mixed = ["hello", 23, True, None]
# print (tables[1])
# print (tables[-1])
# print (numbers[-2])
# print (tables[1:3])
# # modifying list
# tables.append("inventory")

# tables.insert(0,"accounts")

# tables.remove("Orders")
# removed = tables.pop()
# print(tables)
# print(removed)
# csv_files = [f"{table}.csv" for table in tables]
# print(csv_files)
# large_table = [t for t in tables if len(t) > 7]
# print(large_table)


# Creating a dictionary
config = {
    "host": "my-account.snowflakecomputing.com",
    "database": "analytics",
    "schema": "raw",
    "warehouse": "COMPUTE_WH",
    "timeout": 300
}

# print(config.get("port", 443))
# print(config ["host"])

# config["role"] = "data engineer"

# config["timeout"] = 777 
# print(config)
# for key , value in config.items():
#     print(f" {key}: {value}")

# if "password" not in config:
#     print("warning:")

# pipeline_config = {
#     "source" :{
#         "type" : "snowflake",
#         "connection" : config
#     },
#     "destination" : {
#         "type" : "adls",
#         "container" : "raw_data",
#         "path" : "/sales/2024/"
#     }
# }
# print(pipeline_config)

# src_type = pipeline_config["source"]["type"]
# print(src_type)
# upper_config = {k: v.upper() if isinstance(v, str) else v for k, v in config.items()}
# print(upper_config)

# import json

# Reading JSON from a file
# with open("config/pipeline.json", "r") as f:
#     config = json.load(f)  # Returns a Python dict or list

# print(config["database"])  # Access like any dict

# # Writing JSON to a file
# results = {
#     "status": "success",
#     "rows_processed": 15000,
#     "output_files": ["part1.parquet", "part2.parquet"]
# }

# with open("output/results.json", "w") as f:
#     json.dump(results, f, indent=2)  # indent=2 for readable formatting

# # Converting between JSON strings and Python objects
# json_string = json.dumps(results)       # Dict -> JSON string
# back_to_dict = json.loads(json_string)   # JSON string -> Dict

# # Handling JSON lines format (one JSON object per line)
# # Common in streaming data and log files
# records = []
# with open("data/events.jsonl", "r") as f:
#     for line in f:
#         records.append(json.loads(line.strip()))

import os
from pathlib import Path

# pathlib (modern, recommended) vs os (legacy but still common)

# Check if file/directory exists
print(Path("data/sales.csv").exists())      # True/False
print(Path("data/sales.csv").is_file())     # True if it's a file
print(Path("data/").is_dir())               # True if it's a directory

# Create directories
Path("output/reports/2024").mkdir(parents=True, exist_ok=True)
# parents=True: create parent dirs too
# exist_ok=True: don't error if already exists

# List files in a directory
for filepath in Path("data/").glob("*.csv"):
    print(filepath.name)   # Just the filename
    print(filepath.stem)   # Filename without extension
    print(filepath.suffix) # The extension (.csv)

# List files recursively (all subdirectories)
for filepath in Path("data/").rglob("*.parquet"):
    print(filepath)

# Get file info
file_path = Path("data/sales.csv")
if file_path.exists():
    size_mb = file_path.stat().st_size / (1024 * 1024)
    print(f"Size: {size_mb:.2f} MB")

# Chapter 5: Error Handling & Loggi
