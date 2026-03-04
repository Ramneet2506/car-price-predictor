import tkinter as tk
import pickle
import pandas as pd
import numpy as np

# Load model
model = pickle.load(open("Linearregressionmodel.pkl", "rb"))

# Load dataset
car = pd.read_csv("clear_car.csv")

# Get unique values
companies = sorted(car['company'].unique())
models = sorted(car['name'].unique())
years = sorted(car['year'].unique(), reverse=True)
fuels = sorted(car['fuel_type'].unique())


def predict_price():

    name = model_var.get()
    company = company_var.get()
    year = int(year_var.get())
    kms = int(km_entry.get())
    fuel = fuel_var.get()

    prediction = model.predict(
        pd.DataFrame(
            [[name, company, year, kms, fuel]],
            columns=['name', 'company', 'year', 'kms_driven', 'fuel_type']
        )
    )

    result_label.config(text="Estimated Price: ₹ " + str(np.round(prediction[0], 2)))


# GUI
root = tk.Tk()
root.title("Car Price Predictor")
root.geometry("400x450")

title = tk.Label(root, text="🚗 Car Price Predictor", font=("Arial", 16, "bold"))
title.pack(pady=10)


# Company
tk.Label(root, text="Select Company").pack()
company_var = tk.StringVar()
company_var.set(companies[0])
company_menu = tk.OptionMenu(root, company_var, *companies)
company_menu.pack()


# Model
tk.Label(root, text="Select Car Model").pack()
model_var = tk.StringVar()
model_var.set(models[0])
model_menu = tk.OptionMenu(root, model_var, *models)
model_menu.pack()


# Year
tk.Label(root, text="Select Year").pack()
year_var = tk.StringVar()
year_var.set(years[0])
year_menu = tk.OptionMenu(root, year_var, *years)
year_menu.pack()


# Fuel
tk.Label(root, text="Fuel Type").pack()
fuel_var = tk.StringVar()
fuel_var.set(fuels[0])
fuel_menu = tk.OptionMenu(root, fuel_var, *fuels)
fuel_menu.pack()


# Kilometers
tk.Label(root, text="Kilometers Driven").pack()
km_entry = tk.Entry(root)
km_entry.pack()


# Predict Button
predict_btn = tk.Button(root,
                        text="Predict Price",
                        command=predict_price,
                        bg="black",
                        fg="white")
predict_btn.pack(pady=15)


# Result
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack()


root.mainloop()