import pickle
import pickle
import pandas as pd

# Load models
with open('models/slot_model.pkl', 'rb') as file:
    slot_model = pickle.load(file)

with open('models/train_model.pkl', 'rb') as file:
    train_model = pickle.load(file)

# Load data
data = pd.read_excel('data/deliveries.xlsx')

print("All files loaded successfully!")