# Handwritten Digit Recognition

This project implements an AI to recognize handwritten digits using a Convolutional Neural Network (CNN). It is built using TensorFlow and includes a graphical interface created with Pygame that allows users to draw digits and have the model classify them.

## Project Structure

- `hand_writting.py`: A script to train the Convolutional Neural Network on the MNIST dataset.
- `recognition.py`: The main application that launches a graphical interface for drawing digits and testing the model.

## Requirements

To run this project, you will need the following Python packages:

- `numpy`
- `pygame`
- `tensorflow`

You can install them using pip:

```bash
pip install numpy pygame tensorflow
```

## Usage

### 1. Train the Model

Before running the recognition application, you need to train the model. Run the `hand_writting.py` script and specify a filename to save the trained model (e.g., `model.keras`).

```bash
python hand_writting.py model.keras
```

The training process runs for 10 epochs and achieves high accuracy on the MNIST dataset.

### 2. Run the Application

Once the model is trained and saved, you can launch the recognition interface:

```bash
python recognition.py model.keras
```

### How to Use the Interface

1.  **Draw**: Click and drag the mouse inside the grid to draw a digit (0-9).
2.  **Classify**: Click the **Classify** button. The AI's prediction will appear at the top of the window.
3.  **Reset**: Click the **Reset** button to clear the grid and start over.

## Model Details

The neural network is a Sequential model with the following architecture:

1.  **Convolutional Layer**: 32 filters, 3x3 kernel, ReLU activation.
2.  **Max-Pooling Layer**: 2x2 pool size.
3.  **Flatten Layer**: Flattens the 2D arrays into a 1D vector.
4.  **Dense Hidden Layer**: 128 units, ReLU activation.
5.  **Dropout**: 0.5 dropout rate.
6.  **Output Layer**: 10 units (one for each digit), Softmax activation.
