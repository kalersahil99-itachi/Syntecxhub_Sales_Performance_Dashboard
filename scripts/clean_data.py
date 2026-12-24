import pandas as pd, json
raw=pd.read_csv('data/eazydiner_sales_raw.csv');log={'Raw_Rows':len(raw)}
df=raw.drop_duplicates().copy();log['Duplicates_Removed']=len(raw)-len(df)
for c in ['Region','Cuisine','City','Restaurant','Deal_Type','Membership','Platform']: df[c]=df[c].str.strip()
df['City']=df['City'].str.title()
cm=df.dropna(subset=['Cuisine']).drop_duplicates('Restaurant').set_index('Restaurant')['Cuisine']
n=int(df.Cuisine.isna().sum());df['Cuisine']=df.Cuisine.fillna(df.Restaurant.map(cm));log['Cuisine_Filled']=n
rm=df.dropna(subset=['Region']).drop_duplicates('City').set_index('City')['Region']
n=int(df.Region.isna().sum());df['Region']=df.Region.fillna(df.City.map(rm));log['Region_Filled']=n
m=df.Sales.isna();df.loc[m,'Sales']=(df.loc[m,'Bill_Amount']*(1-df.loc[m,'Discount'])).round(2);log['Sales_Recalculated']=int(m.sum())
b=len(df);df=df.dropna(subset=['Booking_Date','Covers','Customer_ID','Profit']);log['Null_Rows_Dropped']=b-len(df)
df['Booking_Date']=pd.to_datetime(df.Booking_Date);df['Year']=df.Booking_Date.dt.year;df['Quarter']='Q'+df.Booking_Date.dt.quarter.astype(str);df['Month']=df.Booking_Date.dt.strftime('%Y-%m')
df['Covers']=df.Covers.astype(int);log['Clean_Rows']=len(df)
df.sort_values('Booking_Date').to_csv('data/eazydiner_sales_clean.csv',index=False,date_format='%Y-%m-%d')
pd.DataFrame([log]).to_csv('data/cleaning_log.csv',index=False);print(json.dumps(log))
y=df.groupby('Year').agg(S=('Sales','sum'),P=('Profit','sum'),B=('Booking_ID','nunique'));y['g']=y.S.pct_change()*100;print(y)
p=df.groupby('Restaurant').Sales.sum().sort_values();print(p.head(3),p.tail(3))
print(df.groupby('Region').Sales.sum(),df.groupby('Cuisine')[['Sales','Profit']].sum())
print(df.Sales.sum(),df.Profit.sum(),df.Booking_ID.nunique())
