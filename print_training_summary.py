import json

with open("models/final/evaluation_metrics.json", "r", encoding="utf-8") as f:
    data = json.load(f)

m = data["stratified_test_metrics"]
cm = m["confusion_matrix"]

print("=" * 65)
print("HASIL TRAINING & EVALUASI RANDOM FOREST v3.0 (ZERO-LEAKAGE)")
print("=" * 65)
print(f"Model Version         : {data['model_version']}")
print(f"Dataset Sumber        : {data['dataset_name']}")
print(f"Jumlah Sampel Bersih  : {data['deduplicated_samples']:,} URLs")
print(f"Data Training (80%)   : {data['train_samples']:,} URLs")
print(f"Data Testing (20%)    : {data['test_samples']:,} URLs")
print("-" * 65)
print(f"Accuracy              : {m['accuracy'] * 100:.2f}%")
print(f"Macro Precision       : {m['macro_average']['precision'] * 100:.2f}%")
print(f"Macro Recall          : {m['macro_average']['recall'] * 100:.2f}%")
print(f"Macro F1-Score        : {m['macro_average']['f1_score'] * 100:.2f}%")
print("-" * 65)
print("CONFUSION MATRIX BREAKDOWN (47,074 Test URLs):")
print(f"  • True Positive  (Phishing terdeteksi)  : {cm['true_positive']:,}")
print(f"  • False Negative (Phishing terlewat)   : {cm['false_negative']:,}")
print(f"  • False Positive (Legit salah dituduh) : {cm['false_positive']:,}")
print(f"  • True Negative  (Legit terverifikasi) : {cm['true_negative']:,}")
print("=" * 65)
