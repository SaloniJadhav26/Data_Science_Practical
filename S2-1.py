#Implement DECISION TREE CLASSIFIER techniques using any data analytics tool.

import pandas as pd
from sklearn.tree import DecisionTreeClassifier

data = {
    'Age' : [22 , 28 , 45 , 56],
    'salary' : [20000 , 38000 , 80000 , 96000],
    'Buy':[0 , 1 , 1 , 1]
}

df = pd.DataFrame(data)

X = df[['Age' , 'salary']]
Y = df['Buy']

model = DecisionTreeClassifier()
model.fit(X,Y)

prediction = model.predict([[30 ,30000]])

print("Prediction = " , prediction)