import seaborn as sns
import matplotlib.pyplot as plt

titanic=sns.load_dataset('titanic')

plt.figure(figsize=(10,6))
plt.hist(titanic['fare'], bins='auto', color='red', edgecolor='black')
plt.title('Histogram of Titanic Fare')
plt.xlabel('Fare')
plt.ylabel('Number of Passengers')  
plt.show()
