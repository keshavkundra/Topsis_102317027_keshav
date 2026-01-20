import sys
import pandas as pd
import numpy as np

def error(msg):
    print("Error:", msg)
    sys.exit(1)

def topsis(input_file, weights, impacts, output_file):

    # Read Excel file
    try:
        data = pd.read_excel(input_file)
    except Exception as e:
        error(f"Input file not found or cannot be read: {e}")

    if data.shape[1] < 3:
        error("Input file must have at least 3 columns.")

    values = data.iloc[:, 1:]

    # Check numeric
    try:
        values = values.astype(float)
    except:
        error("Columns 2 to last must be numeric.")

    if len(weights) != values.shape[1]:
        error("Number of weights must match number of columns.")

    if len(impacts) != values.shape[1]:
        error("Number of impacts must match number of columns.")

    for i in impacts:
        if i != "+" and i != "-":
            error("Impacts must be '+' or '-' only.")

    values = values.values
    weights = np.array(weights)

    # Normalize
    norm = np.sqrt((values ** 2).sum(axis=0))
    normalized = values / norm

    # Apply weights
    weighted = normalized * weights

    # Best and worst
    best = []
    worst = []

    for i in range(weighted.shape[1]):
        if impacts[i] == "+":
            best.append(weighted[:, i].max())
            worst.append(weighted[:, i].min())
        else:
            best.append(weighted[:, i].min())
            worst.append(weighted[:, i].max())

    best = np.array(best)
    worst = np.array(worst)

    # Distances
    d_best = np.sqrt(((weighted - best) ** 2).sum(axis=1))
    d_worst = np.sqrt(((weighted - worst) ** 2).sum(axis=1))

    # Score
    score = d_worst / (d_best + d_worst)

    # Add result
    result = data.copy()
    result["Topsis Score"] = score
    result["Rank"] = result["Topsis Score"].rank(ascending=False).astype(int)

    result.to_excel(output_file, index=False)
    print("TOPSIS completed.")
    print("Output saved as:", output_file)



def main():
    if len(sys.argv) != 4:
        print("Usage: topsis <input_file> <weights> <impacts>")
        print("Example: topsis data.xlsx 1,2,3,4 +,+,-,+")
        sys.exit(1)

    input_file = sys.argv[1]
    weights_str = sys.argv[2]
    impacts_str = sys.argv[3]
    output_file = "output.xlsx"

    try:
        weights = list(map(float, weights_str.split(",")))
    except:
        error("Weights must be numbers separated by commas.")

    impacts = impacts_str.split(",")

    try:
        temp_data = pd.read_excel(input_file)
        num_criteria = temp_data.shape[1] - 1
        if num_criteria < 1:
            error("Input file must have at least 2 columns.")
    except Exception as e:
        error(f"Input file '{input_file}' not found or cannot be read: {e}")

    if len(weights) != num_criteria:
        error("Number of weights must match number of criteria columns.")

    if len(impacts) != num_criteria:
        error("Number of impacts must match number of criteria columns.")

    topsis(input_file, weights, impacts, output_file)


if __name__ == "__main__":
    main()
