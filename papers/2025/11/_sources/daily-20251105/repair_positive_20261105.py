import json
import urllib.parse
from repair_fetch_20261105 import fetch

tests = [
    ("LANGUAGE_SINGLE", "2511.01805", 'titles.title:"language model"'),
    ("LANGUAGE_PLURAL", "2511.01805", 'titles.title:"language models"'),
    ("TRANSFORMER_SINGLE", "2511.00833", 'titles.title:transformer'),
    ("TRANSFORMER_PLURAL", "2511.00797", 'titles.title:transformers'),
    ("RL_WORDS", "2511.01758", 'titles.title:"reinforcement learning"'),
    ("RL_ABBREVIATION", "2511.00796", 'titles.title:RL'),
    ("KERNEL_SINGLE", "2511.00321", 'descriptions.description:kernel'),
    ("KV_HYPHEN", "2511.00321", 'titles.title:"KV-Cache"'),
    ("TRANSFORMERS_CONFIRMED", "2511.01109", 'titles.title:transformers'),
    ("KERNELS_CONFIRMED", "2511.02530", 'descriptions.description:kernels'),
    ("KERNEL_VARIANT", "2511.02530", 'descriptions.description:kernel'),
]
for label, identity, term in tests:
    url = "https://api.datacite.org/dois?" + urllib.parse.urlencode({
        "client-id": "arxiv.content", "query": "doi:10.48550/arxiv." + identity + " AND (" + term + ")", "page[size]": 10})
    raw = fetch("REPAIR_POSITIVE_" + label + "_20261105.json", url)
    if raw:
        result = json.loads(raw)
        print(label, identity, result.get("meta", {}).get("total"), flush=True)
