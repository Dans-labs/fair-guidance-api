import json

from src.fair_guidance.commons import app_settings
from src.fair_guidance.elastics.elastic import es_client, mappings
from src.fair_guidance.elastics.format_data import process_csv_to_object

# Call the function to get the processed data

INDEX_NAME = app_settings.ES_INDEX_NAME

def init_index(index_name, mappings):
    """Creates an index if it doesn't exist yet"""
    try:
        if es_client.indices.exists(index=index_name):
            es_client.indices.delete(index=index_name)
    except Exception as e:
        print("[ERROR] initIndex", e)

    try:
        es_client.indices.create(index=index_name, body=mappings)
        print(f'Index "{index_name}" initialized')
    except Exception as e:
        print("[ERROR] initIndex", e)

# Transform data keys to match mapping
def transform(item):
    return {
        "lodgde": item.get("IRI"),
        "labelguidanceelement": item.get("Title"),
        "descguidanceelement": item.get("Description"),
        "bodyguidanceelement": item.get("UserView"),
        "actor": item.get("Actor"),
        "criterion": item.get("Criterion"),
        "domain": item.get("Domain"),
        "focus": item.get("Focus"),
        "motivation": item.get("Motivation"),
        "test": item.get("Test"),
        "type": item.get("Type"),
        "source": item.get("Source")
    }

def index(data):
    """Indexes data into Elasticsearch"""
    init_index(INDEX_NAME, mappings)
    print("data", json.dumps(data, indent=2))

    bulk_ops = []
    for item in data:
        doc = transform(item)
        bulk_ops.append({"index": {"_index": INDEX_NAME, "_id": doc["lodgde"]}})
        bulk_ops.append(doc)

    bulk_body = "\n".join(json.dumps(op) for op in bulk_ops) + "\n"
    try:
        response = es_client.bulk(refresh=True, body=bulk_body)
        if response.get("errors"):
            error_msg = "[ERROR] Bulk indexing had issues"
            print(error_msg, json.dumps(response["items"], indent=2))
            return error_msg
        else:
            success_msg = f"Successfully indexed {len(response['items']) // 2} records"
            print(success_msg)
            return success_msg
    except Exception as e:
        fail_msg = "[ERROR] Bulk indexing failed"
        print(fail_msg, e)
        return fail_msg


def index_json(tsv_file_path: str):
    """Indexes data from a TSV file into Elasticsearch"""
    init_index(INDEX_NAME, mappings)
    data = process_csv_to_object(tsv_file_path)
    print("data", json.dumps(data, indent=2))

    # Prepare bulk request
    bulk_ops = []
    for doc in data:
        bulk_ops.append({"index": {"_index": INDEX_NAME, "_id": doc["lodgde"]}})
        bulk_ops.append(doc)

    # Send data to Elasticsearch
    try:
        bulk_body = "\n".join(json.dumps(op) for op in bulk_ops) + "\n"
        response = es_client.bulk(refresh=True, body=bulk_body)

        if response.get("errors"):
            error_msg = "[ERROR] Bulk indexing had issues"
            print(error_msg, json.dumps(response["items"], indent=2))
            return error_msg
        else:
            success_msg = f"Successfully indexed {len(response['items']) // 2} records"
            print(success_msg)
            return success_msg
    except Exception as e:
        fail_msg = "[ERROR] Bulk indexing failed"
        print(fail_msg, e)
        return fail_msg

