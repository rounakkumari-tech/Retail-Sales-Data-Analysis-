import numpy as np
data=np.genfromtxt("dataset/retail_sales.csv",
delimiter=",",
skip_header=1,
dtype=str,
encoding="utf-8")

# print("dataset loaded successfully")
# # shape of the dataset 
# print("Dataset Shape:", data.shape)
# # size of the dataset
# print("Dataset Size:", data.size)
# # number of dimensions
# print("Number of Dimensions:", data.ndim)
# # data type
# print("Data Type:", data.dtype)
# # first 5 rows
# print(data[:5])

# # first record
# print(data[0])

# # order ids
# print(data[:, 0])


# # Find all transactions with quantity greater than 5

# quantity = data[:, 6].astype(float)
# result = quantity > 5
# filtered_data = data[result]
# print(filtered_data)

# # Find all transactions where quantity is greater than 3
# quantity=data[:,6].astype(float)
# result=quantity>3
# greater_then_3=data[result]
# print(greater_then_3)

# Find all transactions where unit price is greater than ₹10,000.
# unit_price=np.where(data[:,7]=="","0",data[:,7]).astype(float)
# result=unit_price>10000
# trasaction=data[result]
# print(trasaction)

# Find all transactions from the North region.
# region=data[:,5]
# sales=region=="North"
# sales_in_north=data[sales]
# print(sales_in_north)
# print(sales_in_north.shape)
# print(len(sales_in_north))

# Question 5: Find transactions where:
# Quantity is greater than 5.
#  Region is North
# quantity = data[:, 6].astype(float)
# region = data[:, 5]
# condition=(quantity>5) & (region=="North")
# transaction=data[condition]
# print(transaction)


# Question 6
# Find all transactions where:
# 1. Quantity is greater than 10.
# 2. Unit Price is greater than ₹5,000.
# quantity=data[:,6].astype(float)
# unit_price=np.where(data[:,7]=="","0",data[:,7]).astype(float)
# condition=(quantity>10)& (unit_price>5000)
# transaction=data[condition]
# print(transaction)


# Find transactions where: Region is 
# North OR Region is South

# region=data[:,5] 
# condition=(region=="North") | (region=="South")
# transaction=data[condition]
# print(transaction)

# Find all transactions where the Region is NOT North.
# region=data[:,5]
# condition=~(region =="North")
# transaction=data[condition]
# print(transaction)

# Find all transactions where:Payment 
# Mode is UPI, OR Payment Mode is 
# Credit Card.
# mode=data[:,10]
# condition=(mode=="UPI") | (mode=="Credit Card")
# transaction=data[condition]
# print(transaction)


# Find all transactions where:Quantity 
# is greater than or equal to 5.Quantity
#  is less than or equal to 15.

# quantity=data[:,6].astype(float)
# condition=(quantity>=5)&(quantity<=15)
# transaction=data[condition]
# print(transaction)
# print("total transaction:", np.sum(condition))

# Find all transactions where the 
#PaymentMode is neither UPI nor Cash.

# payment=data[:,10]
# condition=~((payment=="UPI") | (payment=="Cash"))
# transaction=data[condition]
# print(transaction)

# Find all transactions and sort 
#themby Unit_Price in ascending order
# unit_price=np.where(data[:,7]=="","0",data[:,7]).astype(float)
# order_by=np.argsort(unit_price)
# sorted_transactions = data[order_by]
# print(sorted_transactions)

# Now sort all transactions by Unit_Price in descending order
unit_price=np.where(data[:,7]=="",)




