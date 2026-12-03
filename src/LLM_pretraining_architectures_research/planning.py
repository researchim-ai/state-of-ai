"""Illustrative dense/MoE planning arithmetic; no training or network access.

Run with --help. Estimates are not hardware benchmarks or memory-fit guarantees.
"""

import argparse
import json
import math
from pathlib import Path


def positive(value):
    number = float(value)
    if not math.isfinite(number) or number <= 0:
        raise argparse.ArgumentTypeError("expected a finite positive number")
    return number


def estimate(params_b, tokens_b, gpus, effective_tflops, availability, active_params_b=None):
    """Use decimal billions/GB; effective TFLOP/s counts useful model FLOPs."""
    if not all(math.isfinite(x) and x > 0 for x in
               (params_b, tokens_b, gpus, effective_tflops, availability)):
        raise ValueError("all inputs must be finite and positive")
    if availability > 1:
        raise ValueError("availability must be in (0, 1]")
    if isinstance(gpus, bool) or not float(gpus).is_integer():
        raise ValueError("gpus must be a positive integer")
    if active_params_b is not None:
        if not math.isfinite(active_params_b) or not 0 < active_params_b <= params_b:
            raise ValueError("active parameters must be finite and in (0, total parameters]")
    compute_params_b = params_b if active_params_b is None else active_params_b
    flops = 6 * compute_params_b * 1e9 * tokens_b * 1e9
    gpu_hours = flops / (effective_tflops * 1e12 * 3600)
    return {
        "params_b": params_b,
        "active_params_b": active_params_b,
        "estimate_kind": "dense_6ND" if active_params_b is None else "MoE_active_parameter_proxy_not_full_FLOP_counter",
        "compute_parameter_basis_b": compute_params_b,
        "tokens_b": tokens_b,
        "gpus": gpus,
        "effective_model_tflops_per_gpu": effective_tflops,
        "availability": availability,
        "model_flops_6ND": flops,
        "useful_training_gpu_hours": gpu_hours,
        "allocated_gpu_hours": gpu_hours / availability,
        "calendar_days": gpu_hours / (gpus * availability * 24),
        "bf16_weights_gb": 2 * params_b,
        "adam_training_states_gb_16_bytes": 16 * params_b,
        "adam_training_states_gb_18_bytes": 18 * params_b,
        "adam_training_states_gb_20_bytes_separate_fp32_accumulation": 20 * params_b,
        "token_ids_gb_if_all_seen_tokens_materialized_uint32": 4 * tokens_b,
        "native_fp32_model_and_moments_checkpoint_gb_12_bytes_no_gradients": 12 * params_b,
        "full_checkpoint_gb_14_bytes_approx_no_gradients": 14 * params_b,
        "memory_scope": "alternative illustrative layouts, not universal bounds; excludes activations, live gathers, buffers and replication",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--params-b", type=positive, help="total parameters in billions; memory uses this number")
    parser.add_argument("--active-params-b", type=positive, help="MoE: active parameters for a rough compute proxy only")
    parser.add_argument("--tokens-b", type=positive, help="seen training tokens in billions")
    parser.add_argument("--gpus", type=int, default=8)
    parser.add_argument("--effective-tflops", type=positive, default=200)
    parser.add_argument("--availability", type=positive, default=0.8)
    tables = parser.add_mutually_exclusive_group()
    tables.add_argument("--table", action="store_true", help="regenerate the 20N/200N Markdown time table")
    tables.add_argument("--large-table", action="store_true", help="regenerate the large dense 15T-token table")
    tables.add_argument("--moe-table", action="store_true", help="regenerate the MoE memory table; not real training footprints")
    args = parser.parse_args()
    if args.gpus < 1 or args.availability > 1:
        parser.error("gpus >= 1 and 0 < availability <= 1 are required")
    if args.table or args.large_table or args.moe_table:
        data = json.loads(Path(__file__).with_name("planning-scenarios.json").read_text())
        defaults = data["assumptions"]
        if args.large_table:
            print("| Dense размер | D, T токенов | GPU в сценарии | Дни | Выделенные GPU-hours, млн | Checkpoint 14N, TB |")
            print("| --- | ---: | ---: | ---: | ---: | ---: |")
            for row in data["large_dense_scenarios"]:
                result = estimate(row["params_b"], row["tokens_b"], row["gpus"],
                                  defaults["effective_model_tflops_per_gpu"], defaults["availability"])
                print(f"| {row['params_b']:g}B | {row['tokens_b']/1000:g} | {row['gpus']} | "
                      f"{result['calendar_days']:.2f} | {result['allocated_gpu_hours']/1e6:.2f} | "
                      f"{result['full_checkpoint_gb_14_bytes_approx_no_gradients']/1000:.2f} |")
            return
        if args.moe_table:
            print("| Модель / сценарий | Total, B | Active, B | BF16 weights, TB | Примеры Adam states 16–20N, TB | Только states: идеальный минимум GPU 80 GB при 20N |")
            print("| --- | ---: | ---: | ---: | ---: | ---: |")
            for row in data["moe_memory_scenarios"]:
                n = row["params_b"]
                print(f"| {row['name']} | {n:g} | {row['active_params_b']:g} | {2*n/1000:.2f} | "
                      f"{16*n/1000:.2f}–{20*n/1000:.2f} | {math.ceil(20*n/80)} |")
            return
        print("| Параметры | D = 20N, B токенов | D = 200N, B токенов | GPU в сценарии | Дни при 20N | Дни при 200N |")
        print("| --- | ---: | ---: | ---: | ---: | ---: |")
        for row in data["scenarios"]:
            n, g = row["params_b"], row["gpus"]
            results = [estimate(n, ratio*n, g, defaults["effective_model_tflops_per_gpu"],
                                defaults["availability"]) for ratio in (20, 200)]
            print(f"| {n:g}B | {20*n:g} | {200*n:g} | {g} | "
                  f"{results[0]['calendar_days']:.2f} | {results[1]['calendar_days']:.2f} |")
        return
    if args.params_b is None or args.tokens_b is None:
        parser.error("provide --params-b and --tokens-b, or --table")
    if args.active_params_b is not None and args.active_params_b > args.params_b:
        parser.error("active parameters cannot exceed total parameters")
    result = estimate(args.params_b, args.tokens_b, args.gpus,
                      args.effective_tflops, args.availability, args.active_params_b)
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
