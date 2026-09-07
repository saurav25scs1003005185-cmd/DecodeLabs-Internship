# Data Classification Using AI 🤖

## Project 2 - Artificial Intelligence

This project implements a basic supervised machine learning classification model using the Iris dataset.

## Dataset

The Iris dataset contains:

- 150 samples
- 3 classes
- 4 features

The classes are:

- Setosa
- Versicolor
- Virginica

## Algorithm Used

K-Nearest Neighbors (KNN)

The model uses K = 5 neighbors.

## Project Pipeline

1. Load the Iris dataset
2. Split data into training and testing sets
3. Scale the features using StandardScaler
4. Train the KNN classifier
5. Predict the test data
6. Calculate accuracy
7. Calculate F1 score
8. Generate a confusion matrix

## Technologies Used

- Python
- Scikit-learn
- Pandas
- Matplotlib
- Seaborn

## How to Run

Install the required libraries:

```bash
pip install pandas scikit-learn matplotlib seaborn