import pickle
import numpy as np

# Load models once
kmeans = pickle.load(open('models/kmeans.pkl', 'rb'))
clf = pickle.load(open('models/classifier.pkl', 'rb'))
reg = pickle.load(open('models/regressor.pkl', 'rb'))
scaler = pickle.load(open('models/scaler.pkl', 'rb'))

def predict_customer(recency, frequency):
    # Prepare clustering input (3 features as trained)
    data = np.array([[recency, frequency, 1000]])  # dummy monetary for clustering
    data_scaled = scaler.transform(data)

    cluster = int(kmeans.predict(data_scaled)[0])
    loyalty = int(clf.predict([[recency, frequency]])[0])
    spending = float(reg.predict([[recency, frequency, cluster]])[0])

    return cluster, loyalty, round(spending, 2)