def load_corrections(filename):
    corrections = {}
    with open(filename, "r", encoding="utf-8") as f:
        next(f)  # Skip header line
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 2:
                err, corr = parts[0].strip().lower(), parts[1].strip().lower()
                corrections[err] = corr
    return corrections

def calculate_accuracy(pred_file, truth_file):
    pred = load_corrections(pred_file)
    truth = load_corrections(truth_file)

    total = len(truth)
    correct = 0
    for word in truth:
        if word in pred and pred[word] == truth[word]:
            correct += 1

    accuracy = (correct / total) * 100 if total > 0 else 0.0
    return accuracy, correct, total

if __name__ == "__main__":
    pred_file = "output_corrected.txt"
    truth_file = "ground_truth.txt"

    accuracy, correct, total = calculate_accuracy(pred_file, truth_file)
    print(f"Accuracy: {accuracy:.2f}% ({correct}/{total} correct)")
