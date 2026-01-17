#!/usr/bin/env python
# coding: utf-8

# In[6]:


import pandas as pd
data_jeevan = {
    'Region':['North','south','East','West','North','South','East','West'],
    'product':['A','B','A','B','C','C','B','A'],
    'Sales':[150,200,300,400,250,180,220,310],
    'Quantity':[10,15,20,25,12,14,16,18]
}


# In[7]:


df = pd.DataFrame(data_jeevan)
print("sample Dataset:\n", df)


# In[12]:


#step 2:Grouping and Aggregation
#Aggerating sales by region (sum Aggregation)
sales_by_region_jeevan = df.groupby('Region')['Sales'].sum()
print("\ntotal sales by Region:\n", sales_by_region_jeevan)


# In[14]:


#Aggregating Sales and Quantity by product (Mean Aggregation)
mean_by_product_jeevan = df.groupby('product')[['Sales','Quantity']].mean()
print("\nMean Sales and quantity by product:\n",mean_by_product_jeevan)


# In[16]:


#Aggregation count of sales by region (Count Aggregation)
count_by_region_jeevan = df.groupby('Region')['Sales'].count()
print("\ncount of sales Records by Region:\n",count_by_region_jeevan)


# In[18]:


#custom Aggregation: Calculate Min Max ales by region
custom_aggregation_jeevan = df.groupby('Region')['Sales'].agg(['min','max'])
print("\customs Aggregation (Min and Max Sales by Region):\n",custom_aggregation_jeevan)


# In[24]:


#step 3: multi-level Aggregation 
#Aggregation Sales by region and product 
multi_level_agg_jeevan = df.groupby(['Region','product'])['Sales'].sum()
print("\nSales by Region and product:\n", multi_level_agg_jeevan)


# In[29]:


#step 4: Rest Index for multi-Level Aggregation
multi_level_agg_reset_jeevan = multi_level_agg_jeevan.reset_index()
print("\nsales by region and product and product (Reset Index):\n",multi_level_agg_reset_jeevan)


# In[30]:


# step 1: Extended Dataset With Time and Spatioal Data 
data = {'Region': ['North', 'South', 'East', 'West', 'North', 'South', 'East', 'West'],
    'City': ['City1', 'City2', 'City3', 'City4', 'City1', 'City2', 'City3', 'City4'],
    'Product': ['A', 'B', 'A', 'B', 'C', 'C', 'B', 'A'],
    'Sales': [150, 200, 300, 400, 250, 180, 220, 310],
    'Quantity': [10, 15, 20, 25, 12, 14, 16, 18],
    'Date': pd.to_datetime(['2024-01-01', '2024-01-02', '2024-02-01', '2024-02-03',
                            '2024-03-01', '2024-03-02', '2024-04-01', '2024-04-03'])
    
}


# In[35]:


df1 = pd.DataFrame(data)
print("Extended Dataset:\n",df1)


# In[36]:


# Step 2: set Date column as Index (optional)
df.set_index('Date', inplace=True)


# In[37]:


#Aggregating Sales by Month
monthly_sales = df.resample('M')['Sales'].sum()
print("\nTotal Sales by Month:\n", monthly_sales)


# In[38]:


#Aggregating Sales by Quarter
quarterly_sales = df.resample('Q')['Sales'].sum()
print("\nTotal Sales by Quarter:\n,",quarterly_sales)


# In[39]:


# Aggregating Sales by Year
yearly_sales = df.resample('Y')['Sales'].sum()
print("\nTotal Sales by Year:\n", yearly_sales)


# In[40]:


# Reset Index to Restore Original Structure
df.reset_index(inplace=True)


# In[41]:


# Step 3: Aggregating Sales by Region
sales_by_region = df.groupby('Region')['Sales'].sum()
print("\nTotal Sales by Region:\n", sales_by_region)


# In[42]:


# Aggregating Sales by City
sales_by_city = df.groupby('City')['Sales'].sum()
print("\nTotal Sales by City:\n", sales_by_city)


# In[43]:


# Aggregating Sales by Region and City
sales_by_region_city = df.groupby(['Region', 'City'])['Sales'].sum()
print("\nTotal Sales by Region and City:\n", sales_by_region_city)


# In[44]:


# Step 4: Export Spatial Aggregation Results
sales_by_region_city_reset = sales_by_region_city.reset_index()

#sales_by_region_city_reset.to_csv("spatial_aggregation.csv", index=False)
#print("\nSpatial aggregation data saved to 'spatial_aggregation.csv'")


# In[ ]:




