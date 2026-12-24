import numpy as np, pandas as pd
rng=np.random.default_rng(7)
# (restaurant, cuisine, avg bill per cover, take rate, popularity)
R=[('Spice Route Kitchen','North Indian',1400,.16,9),('The Tandoor House','North Indian',1100,.15,8),('Punjab Dhaba Co','North Indian',800,.14,7),
('Sakura Sushi Bar','Asian',2200,.18,5),('Wok & Roll','Asian',1200,.17,7),('Bangkok Street','Asian',1500,.17,4),
('Trattoria Roma','Italian',1900,.18,6),('Pizza Fornello','Italian',1000,.15,8),('Pasta Lane','Italian',1300,.16,3),
('Coastal Curry','South Indian',900,.14,6),('Dosa Darbar','South Indian',500,.12,7),('Malabar Kitchen','South Indian',1100,.15,3),
('The Grill Yard','Continental',2400,.19,4),('Brew & Bites','Continental',1600,.18,8),('Skyline Lounge','Continental',3200,.20,3),
('Sweet Crumbs Cafe','Cafe & Desserts',600,.13,6),('Bean Theory','Cafe & Desserts',700,.13,5),('Choco Lab','Cafe & Desserts',450,.11,2)]
w=np.array([r[4] for r in R],float);w/=w.sum()
cities={'North':['Delhi','Gurugram','Jaipur'],'West':['Mumbai','Pune','Goa'],'South':['Bengaluru','Hyderabad','Chennai'],'East':['Kolkata','Bhubaneswar']}
rw=[.36,.28,.26,.10]
deals=['Instant Discount','Prime Offer','EazyPoints Redemption','No Deal']
dates=pd.date_range('2023-01-01','2025-12-31')
dw=np.array([(1+0.22*(d.year-2023))*(1+0.4*(d.month==12)+0.25*(d.month in (10,11))+0.15*(d.month==2)-0.15*(d.month in (6,7)))*(1.35 if d.weekday()>=4 else 1) for d in dates]);dw/=dw.sum()
N=9500;rows=[]
idx=rng.choice(len(R),N,p=w)
for i in range(N):
    name,cui,avg,take,_=R[idx[i]]
    reg=rng.choice(list(cities),p=rw);city=rng.choice(cities[reg])
    covers=int(rng.choice([1,2,2,2,3,4,4,5,6,8]))
    deal=rng.choice(deals,p=[.35,.2,.15,.3])
    disc={'Instant Discount':rng.choice([.1,.15,.2,.25]),'Prime Offer':rng.choice([.2,.25,.3]),'EazyPoints Redemption':.1,'No Deal':0.0}[deal]
    bill=round(covers*avg*rng.uniform(.8,1.25),2)
    sales=round(bill*(1-disc),2)
    profit=round(bill*take - bill*disc*0.35 + rng.normal(0,bill*0.01),2)
    rows.append(dict(Booking_ID=f'EZD-{200000+i}',Booking_Date=rng.choice(dates,p=dw),Customer_ID=f'CUST-{rng.integers(10000,16000)}',
      Membership=rng.choice(['Prime','Non-Prime'],p=[.3,.7]),Platform=rng.choice(['App','Website'],p=[.78,.22]),Region=reg,City=city,
      Cuisine=cui,Restaurant=name,Deal_Type=deal,Covers=covers,Bill_Amount=bill,Discount=disc,Sales=sales,Profit=profit))
df=pd.DataFrame(rows).sort_values('Booking_Date');df['Booking_Date']=pd.to_datetime(df.Booking_Date).dt.strftime('%Y-%m-%d')
d=df.copy()
for col,frac in [('Region',.012),('Cuisine',.008),('Sales',.01),('Covers',.006),('Customer_ID',.01),('Booking_Date',.004),('Profit',.008)]:
    ix=rng.choice(d.index,int(len(d)*frac),replace=False);d.loc[ix,col]=np.nan
d=pd.concat([d,d.sample(260,random_state=1)]).sample(frac=1,random_state=2)
ix=rng.choice(d.index,150,replace=False);d.loc[ix,'City']=d.loc[ix,'City'].str.upper()
ix=rng.choice(d.index,120,replace=False);d.loc[ix,'Cuisine']=d.loc[ix,'Cuisine'].astype(str).str.replace('nan','')+'  '
d.loc[d.Cuisine.astype(str).str.strip()=='','Cuisine']=np.nan
d.to_csv('data/eazydiner_sales_raw.csv',index=False);print(len(d))
