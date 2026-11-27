"""Integrated command-line application."""
import json, logging, argparse, sys
from pathlib import Path
from .scheduling import fcfs, sjf_non_preemptive, round_robin
from .memory import allocate
from .deadlock import bankers_safety
from .disk import schedule
from .reporting import write_csv, write_summary, create_chart

ROOT = Path(__file__).resolve().parents[1]
logging.basicConfig(filename=ROOT/"activity.log", level=logging.INFO,
                    format="%(asctime)s | %(levelname)s | %(message)s")

def load_data(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    for key in ("processes", "memory", "deadlock", "disk"):
        if key not in data:
            raise ValueError(f"Missing input section: {key}")
    return data

def run_all(data):
    p = data["processes"]
    cpu = {
        "FCFS": fcfs(p),
        "SJF": sjf_non_preemptive(p),
        "Round Robin": round_robin(p, data.get("quantum", 2))
    }
    mem = {
        "First Fit": allocate(data["memory"]["blocks"], data["memory"]["requests"], "first_fit"),
        "Best Fit": allocate(data["memory"]["blocks"], data["memory"]["requests"], "best_fit")
    }
    d = data["deadlock"]
    dead = bankers_safety(d["available"], d["allocation"], d["maximum"])
    disk = {
        "FCFS": schedule(data["disk"]["requests"], data["disk"]["head"], "fcfs"),
        "SSTF": schedule(data["disk"]["requests"], data["disk"]["head"], "sstf")
    }
    return {"cpu": cpu, "memory": mem, "deadlock": dead, "disk": disk}

def show_results(results):
    print("\n=== CPU SCHEDULING ===")
    for name, r in results["cpu"].items():
        print(f"{name:12} | Avg waiting: {r['average_waiting']:>6} | Avg turnaround: {r['average_turnaround']:>6}")
        print("  Gantt:", " -> ".join(f"{x['pid']}[{x['start']}-{x['end']}]" for x in r["gantt"]))
    print("\n=== MEMORY ALLOCATION ===")
    for name, r in results["memory"].items():
        print(f"{name}:")
        for a in r["allocations"]:
            print(f"  {a['request']} ({a['size']} KB): {a['status']}, block={a['allocated_block']}")
        print(f"  Remaining blocks: {r['remaining_blocks']} | Free total: {r['total_free']} KB")
    print("\n=== DEADLOCK / BANKER'S SAFETY ===")
    print("Safe state:", results["deadlock"]["safe"])
    print("Safe sequence:", " -> ".join(results["deadlock"]["safe_sequence"]) or "No safe sequence")
    print("Unfinished:", results["deadlock"]["unfinished_processes"])
    print("\n=== DISK SCHEDULING ===")
    for name, r in results["disk"].items():
        print(f"{name}: order={r['service_order']}, total head movement={r['total_head_movement']}, average seek={r['average_seek']}")

def export_results(results):
    out = ROOT/"output"
    out.mkdir(exist_ok=True)
    cpu_rows = []
    for algo, r in results["cpu"].items():
        cpu_rows.append({"algorithm": algo, "average_waiting": r["average_waiting"],
                         "average_turnaround": r["average_turnaround"]})
    write_csv(cpu_rows, out/"cpu_comparison.csv")
    for algo, r in results["cpu"].items():
        write_csv(r["processes"], out/f"{algo.lower().replace(' ', '_')}_process_metrics.csv")
    write_summary({"CPU": {k: {"average_waiting": v["average_waiting"],
                               "average_turnaround": v["average_turnaround"]} for k,v in results["cpu"].items()},
                   "Deadlock": results["deadlock"],
                   "Disk": {k: {"total_head_movement": v["total_head_movement"],
                                "average_seek": v["average_seek"]} for k,v in results["disk"].items()}},
                  out/"summary.txt")
    chart = create_chart(results["cpu"], out/"cpu_comparison.png")
    logging.info("Full simulation and report export completed")
    return chart

def menu(data):
    while True:
        print("\n========== OS RESOURCE MANAGER ==========")
        print("1. Run complete simulation")
        print("2. CPU scheduling comparison")
        print("3. Memory allocation")
        print("4. Deadlock safety check")
        print("5. Disk scheduling")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                results = run_all(data); show_results(results)
                chart = export_results(results)
                print("\nReports saved in output/. Chart generated:", chart)
            elif choice == "2":
                for name, r in run_all(data)["cpu"].items():
                    print(f"{name}: waiting={r['average_waiting']}, turnaround={r['average_turnaround']}")
            elif choice == "3":
                for name, r in run_all(data)["memory"].items():
                    print(name, r["allocations"], "Remaining:", r["remaining_blocks"])
            elif choice == "4":
                print(run_all(data)["deadlock"])
            elif choice == "5":
                print(run_all(data)["disk"])
            elif choice == "0":
                print("Exiting OS Resource Manager."); break
            else:
                print("Invalid choice. Enter 0-5.")
        except (ValueError, KeyError, TypeError) as e:
            logging.exception("Invalid operation")
            print("Input/operation error:", e)

def main():
    parser = argparse.ArgumentParser(description="Integrated OS Resource Manager")
    parser.add_argument("--input", default=str(ROOT/"sample_input.json"), help="Path to JSON input")
    parser.add_argument("--demo", action="store_true", help="Run all modules once and export reports")
    args = parser.parse_args()
    try:
        data = load_data(args.input)
        logging.info("Application started with input %s", args.input)
        if args.demo:
            results = run_all(data); show_results(results)
            chart = export_results(results)
            print(f"\nExport complete: {ROOT/'output'} (chart generated: {chart})")
        else:
            menu(data)
    except (OSError, json.JSONDecodeError, ValueError, KeyError, TypeError) as e:
        logging.exception("Application startup failed")
        print("Unable to start:", e, file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
