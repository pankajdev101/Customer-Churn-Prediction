# # load csv file
import pandas as pd 
fill=pd.read_csv('Churn.csv') 
df=pd.DataFrame(fill)

# # check null values

null=df.isnull().sum() 

# # check datatype
print(df.dtypes)

# # check shape

print(df.shape) 

#prediction

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier 
from sklearn.metrics import accuracy_score,confusion_matrix,classification_report

fill=pd.read_csv('Churn.csv') 
df=pd.DataFrame(fill) 
df.drop(columns=['customerID','Partner','Dependents','Contract','PaymentMethod',
'TechSupport', 'StreamingTV','StreamingMovies', 'PaperlessBilling'],inplace=True) 


df=pd.get_dummies(df,columns=['gender', 'PhoneService', 'MultipleLines',
       'InternetService', 'OnlineSecurity', 'OnlineBackup', 'DeviceProtection'],drop_first=True)
df['TotalCharges']=pd.to_numeric(df['TotalCharges'],errors='coerce')
x=df.drop('Churn',axis=1) 
y=df['Churn']
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
model=RandomForestClassifier (n_estimators=300,max_depth=10,min_samples_leaf=10,min_samples_split=20,class_weight='balanced') 
model.fit(x_train,y_train)
pre=model.predict(x_test) 
print(accuracy_score(y_test,pre)) 

print(classification_report(y_test,pre)) 

