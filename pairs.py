import argparse
import json


def build_pairs(rows):
    pairs = []
    for row in rows:
        if row["score_a"] == row["score_b"]:
            continue
        if row["score_a"] > row["score_b"]:
            chosen, rejected = row["candidate_a"], row["candidate_b"]
        else:
            chosen, rejected = row["candidate_b"], row["candidate_a"]
        pairs.append({"prompt": row["prompt"], "chosen": chosen, "rejected": rejected})
    return pairs


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source")
    parser.add_argument("output")
    args = parser.parse_args()
    with open(args.source, encoding="utf-8") as file:
        rows = [json.loads(line) for line in file if line.strip()]
    pairs = build_pairs(rows)
    with open(args.output, "w", encoding="utf-8") as file:
        for pair in pairs:
            file.write(json.dumps(pair, sort_keys=True) + "\n")
    print(f"pairs: {len(pairs)}")
    for pair in pairs:
        print(f"chosen: {pair['prompt']} -> {pair['chosen']}")


if __name__ == "__main__":
    main()
