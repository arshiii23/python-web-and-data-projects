# Student Marks Predictor

A beginner machine learning script that uses linear regression to predict marks from study hours.

## How It Works
1. Creates a small dataset of study hours and marks
2. Trains a linear regression model with Scikit-learn
3. Predicts marks for 6 hours of study

## Technologies
Python, Pandas, Scikit-learn

## How to Run
Open a terminal in this project folder, then run:

```bash
pip install pandas scikit-learn
python main.py
```

## Output
```text
Predicted Marks: 105.0
```

Floating-point rounding may change the last digits.

## Limitations
- Uses five made-up data points
- Can predict above 100, which is not a valid mark
- Model performance is not evaluated

## Future Improvements
- Use a real student dataset
- Keep predictions within the valid range
- Evaluate the model on test data

## Author
**Arsheen Shaikh**
