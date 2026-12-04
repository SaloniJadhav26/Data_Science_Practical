#Implement K-NEAREST NEIGHBORS CLASSIFIER techniques using any data analytics tool.

import pandas as pd
from sklearn.neighbors import KNeighborsClassifier

data ={
    'Age': [22 , 27 , 45 , 56],
    'Salary': [20000 , 38000 , 51000 , 95000],
    'Buy': [0 , 0 , 1 , 1]
}

df = pd.DataFrame(data)

X= df[['Age' , 'Salary']]
Y= df['Buy']

model = KNeighborsClassifier(n_neighbors=3)

model.fit(X , Y)

prediction = model.predict([[30 , 30000]])

print("Prediction = " , prediction)