# Spam Email Classifier

A Python script that trains a Naive Bayes model to classify text messages from a labelled dataset, such as spam or not spam.

## How It Works
1. Loads `spam.csv`
2. Converts text into word counts with `CountVectorizer`
3. Splits the data into 80% training and 20% test sets
4. Trains a Multinomial Naive Bayes model on the training set
5. Predicts the label for the sample text "Free money now"

## Technologies
Python, Pandas, Scikit-learn

## How to Run
Place `spam.csv` (with `text` and `label` columns) in this project folder, open a terminal there, then run:

```bash
pip install pandas scikit-learn
python main.py
```

## Limitations
- Model performance is not evaluated yet
- The vocabulary is built before the train/test split
- Only classifies the sample text written in the code

 ## Author
**Arsheen Shaikh**
