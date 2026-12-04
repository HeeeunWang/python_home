import argparse
from helpers import build_engine, sample_documents, query_with_sources

parser = argparse.ArgumentParser()
parser.add_argument("--live", action="store_true")
args = parser.parse_args()
mode = "live" if args.live else "demo"
engine = build_engine(sample_documents(), mode)
result = query_with_sources(engine, "반품 기한은?")
print("1. ", result["answer"])
for source in result["sources"]:
    print(source["name"], source["text"][:80])