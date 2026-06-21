# analytic-flower-numpy

> Plot a polar flower curve analytically — no ML, no deep learning, pure math + NumPy.

![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![License](https://img.shields.io/github/license/ManiAlimohammadi/analytic-flower-numpy)
![Last Commit](https://img.shields.io/github/last-commit/ManiAlimohammadi/analytic-flower-numpy)

Computes and renders a 5-petal polar rose using the closed-form equation
`r = 1 + cos(5θ)` over 1000 sample points. The result is saved as `flower.png`.
No neural networks, no ML frameworks — just the math, NumPy, and Matplotlib.

## Features

- Entirely analytical: radius derived from a trigonometric formula, not approximated
- 1000-point sampling over `[0, 2π]` for a smooth, artifact-free curve
- Polar projection with a filled, semi-transparent petal shading
- Output saved as a high-DPI PNG (`flower.png`) in the working directory

## Installation

```bash
git clone https://github.com/ManiAlimohammadi/analytic-flower-numpy.git
cd analytic-flower-numpy
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Running the script:
1. Samples `θ` over `[0, 2π]` with 1000 points
2. Evaluates `r = 1 + cos(5θ)` at each point
3. Renders the polar plot and saves it to `flower.png`

## Mathematical formula

```
r = 1 + cos(5θ),   θ ∈ [0, 2π]
```

This is a limaçon-rose hybrid in polar coordinates. With the odd multiplier `n = 5`,
the curve traces exactly 5 symmetric petals. Maximum radius is `r = 2` (at `cos(5θ) = 1`)
and the curve passes through the origin where `cos(5θ) = −1`.

## Project structure

```
analytic-flower-numpy/
├── main.py           # plotting script
├── flower.png        # generated output
├── requirements.txt  # numpy, matplotlib
└── README.md
```

## Example output

A symmetric 5-petal flower rendered in a polar projection with a dark-red outline
and a translucent red fill. The origin sits at the center of the figure; dashed
grid lines mark radial intervals.

## License

MIT — see [LICENSE](LICENSE).
