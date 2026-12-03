"""Educational alert-threshold evaluation with synthetic scores.

No model training, real financial data, or predictive validation is claimed.
Run with: python3 transaction-alert-metrics.py
"""
DATA = [
    (0.95, 1), (0.87, 0), (0.80, 1), (0.69, 0),
    (0.62, 1), (0.55, 0), (0.48, 1), (0.43, 0),
    (0.30, 0), (0.28, 1), (0.16, 0), (0.08, 0),
]

def evaluate(threshold: float):
    tp = fp = tn = fn = 0
    for score, actual in DATA:
        flagged = score >= threshold
        if flagged and actual:
            tp += 1
        elif flagged:
            fp += 1
        elif actual:
            fn += 1
        else:
            tn += 1
    precision = tp / (tp + fp) if tp + fp else None
    recall = tp / (tp + fn) if tp + fn else None
    return tp, fp, tn, fn, precision, recall

if __name__ == "__main__":
    for threshold in (0.30, 0.50, 0.70):
        tp, fp, tn, fn, precision, recall = evaluate(threshold)
        print(f"{threshold:.2f}: TP={tp}, FP={fp}, TN={tn}, FN={fn}, "
              f"precision={precision:.1%}, recall={recall:.1%}")
