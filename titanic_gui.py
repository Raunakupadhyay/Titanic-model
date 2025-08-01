import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from tkinter import *
from tkinter import messagebox

# ==== Prepare and train model ====
df = pd.read_csv('Titanic-Dataset.csv')
df = df[['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare', 'Embarked', 'Survived']]
df = df.dropna()
df = pd.get_dummies(df, columns=['Sex', 'Embarked'], drop_first=True)

X = df.drop('Survived', axis=1)
y = df['Survived']

model = LogisticRegression(max_iter=1000)
model.fit(X, y)

# ==== GUI Function ====
def predict_survival():
    try:
        pclass = int(entry_pclass.get())
        sex = sex_var.get()
        age = float(entry_age.get())
        sibsp = int(entry_sibsp.get())
        parch = int(entry_parch.get())
        embarked = embark_var.get()

        # Encode input
        sex_male = 1 if sex == "male" else 0
        embarked_Q = 1 if embarked == "Q" else 0
        embarked_S = 1 if embarked == "S" else 0

        # Build input vector
        input_data = [[pclass, age, sibsp, parch, fare, sex_male, embarked_Q, embarked_S]]
        prediction = model.predict(input_data)[0]

        if prediction == 1:
            result = "Survived ✅"
        else:
            result = "Did NOT Survive ❌"

        messagebox.showinfo("Prediction Result", result)

    except Exception as e:
        messagebox.showerror("Error", f"Invalid input: {e}")

# ==== Build GUI ====
root = Tk()
root.title("Titanic Survival Predictor")

Label(root, text="Pclass (1/2/3):").grid(row=0, column=0)
entry_pclass = Entry(root)
entry_pclass.grid(row=0, column=1)

Label(root, text="Sex:").grid(row=1, column=0)
sex_var = StringVar(value="male")
OptionMenu(root, sex_var, "male", "female").grid(row=1, column=1)

Label(root, text="Age:").grid(row=2, column=0)
entry_age = Entry(root)
entry_age.grid(row=2, column=1)

Label(root, text="SibSp:").grid(row=3, column=0)
entry_sibsp = Entry(root)
entry_sibsp.grid(row=3, column=1)

Label(root, text="Parch:").grid(row=4, column=0)
entry_parch = Entry(root)
entry_parch.grid(row=4, column=1)

Label(root, text="Fare:").grid(row=5, column=0)
entry_fare = Entry(root)
entry_fare.grid(row=5, column=1)

Label(root, text="Embarked:").grid(row=6, column=0)
embark_var = StringVar(value="S")
OptionMenu(root, embark_var, "S", "C", "Q").grid(row=6, column=1)

Button(root, text="Predict", command=predict_survival).grid(row=7, columnspan=2, pady=10)

root.mainloop()
