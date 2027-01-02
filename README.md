# Spinning Circles

A Python programme which recreates drawings (by hand) using Fourier series and ‘spinning’ circles (epicycles).

## Functionality

Users can use their mouse to draw a figure and then view how this figure can be re-created using spinning circles.

The Discrete Fourier Transform (DFT) is used to analyse 2D x,y co-ordinates representing a user’s drawing and produce Fourier coefficients. These coefficients are then used to produce spinning vectors – the movement of these vectors re-creates the original drawing.

Fourier analysis, complex numbers, signal processing and mathematical visualisation are analysed within this project.

## Screenshot

Figure 1 shows the ‘Spinning Circles’ programme.

![Figure 1: The Spinning Circles programme](assets/screenshot.png)

## Features

- Interactive mouse-driven drawing.
- Two separate areas (for drawing and re-creating a figure using Fourier analysis).
- An implemented (hand-written) version of the Discrete Fourier Transform.
- Converting 2D x,y co-ordinates to complex numbers.
- Computing Fourier coefficients, as well as amplitudes, phases and frequencies.
- Sorting Fourier components according to their amplitudes.
- Animated re-creation of a figure using epicycles.
- Controlling the number of spinning circles used to re-create a figure.
- Hiding/showing spinning circles.
- Clearing and re-drawing figures.

## Mathematics

The Discrete Fourier Transform is used within this programme:

\[
X[k] = \sum_{n=0}^{N-1} x[n]e^{-i2\pi kn/N}
\]

The inverse DFT is used to re-create a data set:

\[
x[n] = \frac{1}{N}\sum_{k=0}^{N-1}X[k]e^{i2\pi kn/N}
\]

Each Fourier coefficient corresponds to a spinning vector with:

- **Radius** – controlled by the magnitude of the Fourier coefficient.
- **Initial angle** – controlled by the phase of the Fourier coefficient.
- **Rotation rate and direction** – controlled by the frequency of the Fourier coefficient.

The programme re-creates a figure by summing these spinning vectors.

## Software

Python, NumPy and Tkinter are used within this programme. Complex Number Arithmetic, Discrete Fourier Transforms and Fourier series are also utilised.

## Installation

1. Clone the programme from source control:

   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Change to the programme’s working directory:

   ```bash
   cd Spinning_Circles
   ```

3. Install programme requirements:

   ```bash
   pip install -r requirements.txt
   ```

4. Execute the programme:

   ```bash
   python main.py
   ```

## Programme Organisation

```text
Spinning_Circles/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── assets/
    └── screenshot.png
```

## Future Work

- Control of animation speed.
- Ability to save animations as a GIF file.
- Further optimisation of the programme’s Fourier analysis.
- Improved programme visualisation.

## Learning

This programme analyses how mathematical techniques can be applied within computer programmes. Specifically, the programme looks at:

- Fourier analysis and breaking down signals into their component frequencies.
- Complex numbers and Euler’s equation.
- Representing signals using discrete values.
- Mathematical modelling and visualisation.
- Programming a Graphical User Interface (GUI) based on events.

The programme was produced as an individual project relating to Python, Computer Science and Applied Mathematics.