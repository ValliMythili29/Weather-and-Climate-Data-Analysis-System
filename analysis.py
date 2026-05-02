import pandas as pd
import matplotlib.pyplot as plt

#to CSV File conversion
df=pd.read_excel("C:/Users/malla/Desktop/Practice/Course_Project/dataset_python.xlsx")
df.to_csv("C:/Users/malla/Desktop/Practice/Course_Project/dataset_python.csv",index=False)

#DATA CLEANING
#print(df.isna().sum())
df["Date"]=pd.to_datetime(df["Date"])
df["Year"]=df["Date"].dt.year
df["Month"]=df["Date"].dt.month
df["Avg Temp"]=(df["Temp Min"]+df["Temp Max"])/2
df.sort_values(by="Date",inplace=True)
#print(df.duplicated().to_string())
#df.to_csv("Cleaned_dataset.csv",index=False)

#DATA ANALYSIS
#monthly_avg_temp_trend
monthly_temp_trend=df.groupby('Month')['Avg Temp'].mean()
print(monthly_temp_trend)
#visualisation
plt.plot(monthly_temp_trend,color='r',linestyle='-',marker='o',label='Avg_monthly_temp')
plt.xlabel("Months")
plt.ylabel("Avg_temp")
plt.legend()
plt.show()

#monthly_rain_trend
rain_avg_monthly=df.groupby('Month')['Rain'].mean()
print(rain_avg_monthly)
#visualisation
plt.plot(rain_avg_monthly,marker='x',label='Monthly_avg_rain',linestyle=':',color='g')
plt.xlabel("Months")
plt.ylabel("Avg_rain")
plt.legend()
plt.show()

#yearly_avg_temp_trend
yearly_temp_trend=df.groupby('Year')['Avg Temp'].mean()
print(yearly_temp_trend.to_string())
#visualisation
plt.plot(yearly_temp_trend,marker="o",label='yearly_avg_temp',linestyle='--',color='k')
plt.xlabel("Years")
plt.ylabel("Avg_temperature")
plt.legend()
plt.show()

#yearly_rain_trend
yearly_rain_avg=df.groupby('Year')['Rain'].mean()
print(yearly_rain_avg.to_string())
#visualisation
plt.plot(yearly_rain_avg,marker="o",label='Yearly_avg_rain',linestyle='-.',color='b')
plt.xlabel("Years")
plt.ylabel("Avg_rain")
plt.legend()
plt.show()

#Hot days 
threshold=df['Avg Temp'].quantile(0.95)
print(threshold)
threshold_days=df[df['Avg Temp']>threshold]
threshold_days_year=threshold_days.groupby('Year').size()
print(threshold_days_year)
#Visualisation
plt.plot(threshold_days_year, alpha=0.4, label='Original',color='r')
plt.plot(threshold_days_year.rolling(5).mean(),marker='o',label='Smoothed',color='g')
plt.title("Extreme Hot Days per Year")
plt.xlabel("Year")
plt.ylabel("Count")
plt.show()

#Cold days
thres=df['Avg Temp'].quantile(0.01)
print(thres)
thres_days=df[df['Avg Temp']<thres]
thres_days_year=thres_days.groupby('Year').size()
print(thres_days_year)
#Visualisation
plt.plot(thres_days_year,alpha=0.4,label='Original')
plt.plot(threshold_days_year.rolling(5).mean(),marker='o',label='Smoothed',color='g')
plt.title("Extreme Cold Days per Year")
plt.xlabel("Year")
plt.ylabel("Count")
plt.show()