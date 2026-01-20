# TOPSIS – Python Package

A Python implementation of the **TOPSIS (Technique for Order Preference by Similarity to Ideal Solution)**

---

##  Installation

Install the package from PyPI:

```bash
pip install topsis-keshav 102317027
```

## Usage
```bash
topsis <input_file> <weights> <impacts>
```

## Example
```bash
topsis data.xlsx 1,1,1,1 +,+,+,-
```

This will generate an output file named:
output.xlsx

## Arguments

| Argument   | Description                                    |
| ---------- | ---------------------------------------------- |
| input_file | Excel file containing the dataset              |
| weights    | Comma-separated numeric weights (e.g. 1,2,3,4) |
| impacts    | Comma-separated impacts (+ or -)               |

## Input File Format
The input Excel file must have:

At least 3 columns

First column → Alternatives (names/IDs)

Remaining columns → Numeric criteria values

### Example
| Alternative | Cost | Quality | Speed | Reliability |
| ----------- | ---- | ------- | ----- | ----------- |
| A1          | 250  | 7       | 9     | 8           |
| A2          | 200  | 8       | 7     | 9           |
| A3          | 300  | 6       | 8     | 7           |


## Output
The output Excel file (output.xlsx) will contain:

Original data

Topsis Score

Rank (1 = Best)

## Requirements
Python ≥ 3.7

pandas

numpy

openpyxl

## Author
Keshav Kundra
Email: kkundra_be23@thapar.edu



## License
This project is licensed under the MIT License.



