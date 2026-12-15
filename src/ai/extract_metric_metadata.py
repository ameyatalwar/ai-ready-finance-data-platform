import json
from src.semantic.metric_catalog import load_metric_catalog

def extract_metric_metadata(metric_catalog):
    metric_records = []

    for metric_name, metric_definition in metric_catalog["metrics"].items():
        metric_record = {"metric_name": metric_name,
                         "definition": metric_definition
                         }

        metric_records.append(metric_record)

    return metric_records


def main():
    metric_catalog = load_metric_catalog()
    metric_records = extract_metric_metadata(metric_catalog)
    print(json.dumps(metric_records, indent=4))

if __name__ == "__main__":
    main()
