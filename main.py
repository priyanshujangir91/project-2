
import tkinter as tk
import numpy as np

root = tk.Tk()
root.title("The Spinning Circles Artist")
root.geometry("1250x700")
root.resizable(False, False)

points = []

fourier_coefficients = None
fourier_frequencies = None

time_value = 0
previous_endpoint = None
animation_id = None

number_of_circles = 20
total_samples = 0
show_circles = True

canvas_width = 450
canvas_height = 450

main_frame = tk.Frame(root)
main_frame.pack(pady=20)

drawing_frame = tk.Frame(main_frame)
drawing_frame.grid(row=0, column=0, padx=20)

animation_frame = tk.Frame(main_frame)
animation_frame.grid(row=0, column=1, padx=20)

drawing_label = tk.Label(
    drawing_frame,
    text="Drawing Area",
    font=("Arial", 16, "bold")
)
drawing_label.pack(pady=10)

animation_label = tk.Label(
    animation_frame,
    text="Fourier Reconstruction",
    font=("Arial", 16, "bold")
)
animation_label.pack(pady=10)

drawing_canvas = tk.Canvas(
    drawing_frame,
    width=canvas_width,
    height=canvas_height,
    bg="white",
    highlightthickness=1,
    highlightbackground="black"
)
drawing_canvas.pack()

animation_canvas = tk.Canvas(
    animation_frame,
    width=canvas_width,
    height=canvas_height,
    bg="white",
    highlightthickness=1,
    highlightbackground="black"
)
animation_canvas.pack()


def start_drawing(event):
    global last_x, last_y

    last_x = event.x
    last_y = event.y

    points.append((event.x, event.y))


def draw(event):
    global last_x, last_y

    drawing_canvas.create_line(
        last_x,
        last_y,
        event.x,
        event.y,
        fill="black",
        width=2
    )

    last_x = event.x
    last_y = event.y

    points.append((event.x, event.y))


drawing_canvas.bind("<Button-1>", start_drawing)
drawing_canvas.bind("<B1-Motion>", draw)


def show_points():
    print(points)


def calculate_dft(complex_points):
    N = len(complex_points)
    coefficients = []

    for k in range(N):
        total = 0

        for n in range(N):
            angle = -2 * np.pi * k * n / N
            exponential = np.exp(1j * angle)
            total += complex_points[n] * exponential

        coefficients.append(total)

    return np.array(coefficients)


def convert_to_complex():
    global fourier_coefficients
    global fourier_frequencies
    global time_value
    global previous_endpoint
    global animation_id
    global total_samples

    if len(points) < 2:
        print("Draw something first!")
        return

    if animation_id is not None:
        root.after_cancel(animation_id)
        animation_id = None

    animation_canvas.delete("all")

    complex_points = np.array([
        complex(x, y) for x, y in points
    ])

    N = len(complex_points)
    total_samples = N

    coefficients = calculate_dft(complex_points)

    amplitudes = np.abs(coefficients) / N
    phases = np.angle(coefficients)
    frequencies = np.fft.fftfreq(N) * N

    indices = np.argsort(amplitudes)[::-1]

    coefficients = coefficients[indices]
    amplitudes = amplitudes[indices]
    phases = phases[indices]
    frequencies = frequencies[indices]

    fourier_coefficients = coefficients
    fourier_frequencies = frequencies

    time_value = 0
    previous_endpoint = None

    animate()


def epicycle(t, coefficients, frequencies):
    position = 0 + 0j
    circle_data = []

    N = total_samples

    for coefficient, frequency in zip(coefficients, frequencies):
        previous_position = position

        angle = 2 * np.pi * frequency * t

        rotating_vector = (
            coefficient / N * np.exp(1j * angle)
        )

        position += rotating_vector

        radius = abs(coefficient) / N

        circle_data.append((
            previous_position,
            position,
            radius
        ))

    return position, circle_data


def draw_epicycles(t, coefficients, frequencies):
    animation_canvas.delete("epicycle")

    endpoint, circle_data = epicycle(
        t,
        coefficients,
        frequencies
    )

    for start, end, radius in circle_data:

        if show_circles:
            animation_canvas.create_oval(
                start.real - radius,
                start.imag - radius,
                start.real + radius,
                start.imag + radius,
                outline="blue",
                width=1,
                tags="epicycle"
            )

        animation_canvas.create_line(
            start.real,
            start.imag,
            end.real,
            end.imag,
            fill="red",
            width=2,
            tags="epicycle"
        )

    return endpoint


def animate():
    global time_value
    global previous_endpoint
    global animation_id

    if fourier_coefficients is None:
        return

    endpoint = draw_epicycles(
        time_value,
        fourier_coefficients[:number_of_circles],
        fourier_frequencies[:number_of_circles]
    )

    if previous_endpoint is not None:
        animation_canvas.create_line(
            previous_endpoint.real,
            previous_endpoint.imag,
            endpoint.real,
            endpoint.imag,
            fill="green",
            width=2,
            tags="trace"
        )

    previous_endpoint = endpoint

    time_value += 0.005
    time_value %= 1

    animation_id = root.after(16, animate)


def change_circle_count(value):
    global number_of_circles
    global previous_endpoint

    number_of_circles = int(float(value))
    previous_endpoint = None

    animation_canvas.delete("trace")


def toggle_circles():
    global show_circles

    show_circles = not show_circles

    if show_circles:
        circle_button.config(text="Hide Circles")
    else:
        circle_button.config(text="Show Circles")


def clear_image():
    global fourier_coefficients
    global fourier_frequencies
    global time_value
    global previous_endpoint
    global animation_id
    global total_samples

    if animation_id is not None:
        root.after_cancel(animation_id)
        animation_id = None

    points.clear()

    fourier_coefficients = None
    fourier_frequencies = None

    time_value = 0
    previous_endpoint = None
    total_samples = 0

    drawing_canvas.delete("all")
    animation_canvas.delete("all")


controls_frame = tk.Frame(root)
controls_frame.pack(pady=10)

button_frame = tk.Frame(controls_frame)
button_frame.pack(pady=5)

show_button = tk.Button(
    button_frame,
    text="Show Points",
    command=show_points,
    width=16
)
show_button.grid(row=0, column=0, padx=8)

fourier_button = tk.Button(
    button_frame,
    text="Start Fourier Animation",
    command=convert_to_complex,
    width=22
)
fourier_button.grid(row=0, column=1, padx=8)

circle_button = tk.Button(
    button_frame,
    text="Hide Circles",
    command=toggle_circles,
    width=16
)
circle_button.grid(row=0, column=2, padx=8)

clear_button = tk.Button(
    button_frame,
    text="Clear & Redraw",
    command=clear_image,
    width=16
)
clear_button.grid(row=0, column=3, padx=8)

slider_frame = tk.Frame(controls_frame)
slider_frame.pack(pady=5)

slider_label = tk.Label(
    slider_frame,
    text="Number of Circles"
)
slider_label.grid(row=0, column=0, padx=10)

circle_slider = tk.Scale(
    slider_frame,
    from_=1,
    to=100,
    orient=tk.HORIZONTAL,
    command=change_circle_count,
    length=250
)
circle_slider.set(20)
circle_slider.grid(row=0, column=1, padx=10)

root.mainloop()
