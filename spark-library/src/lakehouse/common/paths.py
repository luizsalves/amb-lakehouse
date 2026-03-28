def s3_path(layer: str, domain: str, dataset: str) -> str:
    return f"s3a://lakehouse/{layer}/{domain}/{dataset}/"
