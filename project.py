#!/usr/bin/env python
# coding: utf-8

# In[3]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
sns.set_style("whitegrid")


# In[4]:


df=pd.read_csv("C:\\Users\\Dell\\Downloads\\UpdatedResumeDataSet.csv.zip")
df


# In[5]:


df.info


# In[6]:


df.shape


# In[7]:


df.describe()


# In[8]:


df.isnull().sum()


# In[9]:


sns.histplot(df["Category"])


# In[10]:


df.head()


# In[ ]:





# 
# df["Resume_Length"] = df["Resume"].astype(str).apply(len)
# 
# plt.figure(figsize=(10, 5))
# 
# sns.boxplot(data=df, x="Resume_Length", color="skyblue")
# 
# plt.title("Distribution of Resume Length")
# plt.xlabel("Resume Length (Number of Characters)")
# plt.ylabel("")
# 
# plt.show()

# In[11]:


df["Resume_Length"] = df["Resume"].astype(str).apply(len)

plt.figure(figsize=(10, 5))

sns.boxplot(data=df, x="Resume_Length", color="skyblue")

plt.title("Distribution of Resume Length")
plt.xlabel("Resume Length (Number of Characters)")
plt.ylabel("")

plt.show()


# In[ ]:




