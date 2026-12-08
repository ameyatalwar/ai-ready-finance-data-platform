import yaml
from src.config import METRICS_PATH

def load_metric_catalog():
    with open(METRICS_PATH,"r", encoding = "utf-8") as file:
        metric_catalog = yaml.safe_load(file)
    return metric_catalog

def get_metric(metric_name, metric_catalog):
    metric = metric_catalog["metrics"].get(metric_name)

    if metric is None:
        raise ValueError(f"Metric '{metric_name}' is not defined in the semantic catalog")
    return metric
