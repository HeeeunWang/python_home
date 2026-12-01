import argparse
from helpers import direct_answer, load_environment

parser = argparse.ArgumentParser()
parser.add_argument("--live", action="store_true")
args = parser.parse_args()
config = load_environment()
print("key setting: ", bool(config["key"]))
print("model setting: ", bool(config["model"]))
if args.live:
    print(direct_answer("파이썬 리스트를 한 문장으로 설명해 주세요."))
else:
    print("실제 API 호출 없음. --live에서만 호출합니다.")