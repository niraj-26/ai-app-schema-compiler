import json
import time
from pipeline import run_pipeline

def run_evaluation():
    with open("evaluation.json") as f:
        data = json.load(f)

    all_prompts = [
        {"prompt": p, "type": "real"} for p in data["real_prompts"]
    ] + [
        {"prompt": p, "type": "edge_case"} for p in data["edge_cases"]
    ]

    results = []

    for i, item in enumerate(all_prompts):
        print(f"\nTesting {i+1}/{len(all_prompts)}: {item['prompt'][:60]}...")

        start = time.time()
        output = run_pipeline(item["prompt"])
        elapsed = round(time.time() - start, 2)

        results.append({
            "prompt": item["prompt"],
            "type": item["type"],
            "status": output["status"],
            "time_seconds": elapsed,
            "final_status": output.get("stages", {})
                                  .get("final", {})
                                  .get("status", "unknown")
        })

        print(f"  Status: {output['status']} | Time: {elapsed}s")

    # Metrics calculate karo
    total = len(results)
    success = sum(1 for r in results if r["status"] == "success")
    failed = total - success

    real_success = sum(1 for r in results
                      if r["type"] == "real" and r["status"] == "success")
    edge_success = sum(1 for r in results
                      if r["type"] == "edge_case" and r["status"] == "success")

    avg_time = round(sum(r["time_seconds"] for r in results) / total, 2)

    metrics = {
        "total_prompts": total,
        "success_count": success,
        "failed_count": failed,
        "success_rate": f"{round(success/total*100)}%",
        "real_prompts_success": f"{real_success}/10",
        "edge_cases_success": f"{edge_success}/10",
        "average_time_seconds": avg_time,
        "results": results
    }

    with open("evaluation_results.json", "w") as f:
        json.dump(metrics, f, indent=2)

    print("\n" + "="*50)
    print(f"✅ Success Rate: {metrics['success_rate']}")
    print(f"✅ Real Prompts: {metrics['real_prompts_success']}")
    print(f"✅ Edge Cases: {metrics['edge_cases_success']}")
    print(f"✅ Avg Time: {avg_time}s")
    print("✅ Results saved to evaluation_results.json")

if __name__ == "__main__":
    run_evaluation()