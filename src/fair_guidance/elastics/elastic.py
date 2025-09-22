import json
from pathlib import Path

from src.fair_guidance.commons import app_settings


from elasticsearch import Elasticsearch

def get_es_client():
    es_url = getattr(app_settings, 'ES_URL', None) or 'http://localhost:9200'
    es_user = getattr(app_settings, 'ES_USER', None)
    es_password = getattr(app_settings, 'ES_PASSWORD', None)

    if es_user and es_password:
        return Elasticsearch(es_url, basic_auth=(es_user, es_password))  # for ES 8+
    return Elasticsearch(es_url)


es_client = get_es_client()


def load_mapping():
    resource_path = Path(app_settings.ES_OSTRAILS_MAPPINGS)
    with open(resource_path, 'r') as f:
        return json.load(f)

mappings = load_mapping()
