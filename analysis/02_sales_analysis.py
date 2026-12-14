import numpy as np
data=np.genfromtxt("dataset/retail_sales.csv",
                   delimiter=",",
                   skip_header=1,
                   dtype=str,
                   encoding="utf-8")

# dataset information
print("Retail Sales Data Analysis ")
print("Total Records",data.shape[0])
print("Total columns",data.shape[1])
print("\nColumn Names:")
print([
    "Order_ID",
    "Date",
    "Customer_ID",
    "Product",
    "Category",
    "Region",
    "Quantity",
    "Unit_Price",
    "Cost_Price",
    "Discount",
    "Payment_Mode"
])

quantity=data[:,6].astype(float)
unit_price=np.where(data[:,7]=="","0",data[:,7]).astype(float)
cost_price=np.where(data[:,8]=="","0",data[:,8]).astype(float)
discount=data[:,9].astype(float)

print("quantity",quantity[:10])
print("unit_price:", unit_price[:10])
print("cost_price:", cost_price[:10])
print("discount:", discount[:10])


# question1-Business question: How much total revenue has the retail business generated from all transactions?
# revenue=quantity*unit_price
# total_revenue=np.sum(revenue)
# print("total revenue=",total_revenue)


# Business question: How much profit has the retail business generated from all transactions?
# cost=quantity*cost_price
# total_cost=np.sum(cost)
# revenue=quantity*unit_price
# total_revenue=np.sum(revenue)
# total_profit=total_revenue-total_cost
# print("total profit=",total_profit)

# Business question: How many products has the business sold in total?
# total_quantity=np.sum(quantity)
# print("total unit sold=",total_quantity)

# Business question: On average, how much money does a customer spend per transaction?
# revenue=quantity*unit_price
# total_revenue=np.sum(revenue)
# total_orders=len(data)
# averge_order_value=total_revenue/total_orders
# print("total orders=",total_orders)
# print("average order value = Rs",averge_order_value)

# Business question: Which transaction generated the highest revenue?
# revenue=quantity*unit_price
# highest_revenue=np.max(revenue)
# highest_index=np.argmax(revenue)
# print("highest revenue =",highest_revenue)
# print("highest index =",highest_index)
# print(data[highest_index])


# Which transaction generated the lowest revenue?
# revenue=quantity*unit_price
# lowest_revenue=np.min(revenue)
# lowest_index=np.argmin(revenue)
# print("lowest revenue=",lowest_revenue)
# print("lowest_index=",lowest_index)
# print(data[lowest_index])

# Business question: Which product generated the highest total revenue?
# revenue=quantity*unit_price
# products = data[:, 3]
# unique_products = np.unique(products)
# print(unique_products)
# product_revenues=[]
# for product in unique_products:
#     condition=products==product
#     product_revenue=np.sum(revenue[condition])
#     product_revenues.append(product_revenue)
# highest_index=np.argmax(product_revenue)

# print("highest_revenue_product",unique_products[highest_index])
# print("total revenue:",product_revenues[highest_index])

# Business question: Which product generates the highest total profit?
# revenue=quantity*unit_price
# cost=quantity*cost_price
# profit=revenue-cost
# products=data[:,3]
# unique_product=np.unique(products)
# products_profit=[]
# for product in unique_product:
#     condition=product==products
#     product_profit=np.sum(profit[condition])
#     products_profit.append(product_profit)

# highest_profit_index=np.argmax(products_profit)

# print("highest product profit:",unique_product[highest_profit_index])
# print("profit:",products_profit[highest_profit_index])    

# Business question: Which product category generates the highest total revenue?
# revenue=quantity*unit_price
# categorys=data[:,4]
# unique_category=np.unique(categorys)
# product_category_revenue=[]
# for category in unique_category:
#     condition=category==categorys
#     category_revenue=np.sum(revenue[condition])
#     product_category_revenue.append(category_revenue)

# highest_category_revenue_index=np.argmax(product_category_revenue)
# print("highest revenue generating category:",unique_category[highest_category_revenue_index])
# print("highest revenue of category is :",product_category_revenue[highest_category_revenue_index])    

# Business question: Which category has the highest profit margin?
# categorys=data[:,4]
# unique_category=np.unique(categorys)
# revenue=quantity*unit_price
# cost=quantity*cost_price
# profit=revenue-cost
# product_category=[]
# for category in unique_category:
#     condition=category==categorys
#     category_revenue = np.sum(revenue[condition])
#     category_profit = np.sum(profit[condition])
#     category_margin = (category_profit / category_revenue) * 100
#     product_category.append(category_margin)
#     print(category, "Profit Margin:", product_category, "%")

# highest_profit_index=np.argmax(product_category)


# print("highest profit margin category: ", unique_category[highest_profit_index])
# print("highest profit margin is:",product_category[highest_profit_index],"%")

# Business question: Which five products generate the highest total revenue?
# product=data[:,3]
# unique_product=np.unique(product)
# revenue=quantity*unit_price
# revenue_product=[]
# for products in unique_product:
#     condition=products==product
#     product_revenue=np.sum(revenue[condition])
#     revenue_product.append(product_revenue)

# sorted_index=np.argsort(revenue_product)[::-1]
# print("5 highest revenue product:",unique_product[sorted_index[:5]])    

# Business question: Which region generates the highest total revenue?
# revenue=quantity*unit_price
# region = np.where(data[:, 5] == "", "Unknown", data[:, 5])
# unique_region=np.unique(region)
# region_revenue=[]
# for regions in unique_region:
#     condition=regions==region
#     revenue_of_region=np.sum(revenue[condition])
#     region_revenue.append(revenue_of_region)

# revenue_index=np.argmax(region_revenue)
# print("region with highest revenue:",unique_region[revenue_index]) 

# Business question: What is the average revenue per transaction in each region?
# revenue=quantity*unit_price
# region=np.where(data[:,5]=="","unknown",data[:,5])
# unique_region=np.unique(region)
# sales_average=[]
# for regions in unique_region:
#     condition=regions==region
#     total_revenue=np.sum(revenue[condition])
#     total_transaction=np.sum(condition)
#     average_sale=total_revenue/total_transaction
#     sales_average.append(average_sale)

#     print(regions,"average sales of each region:",average_sale)  

# Business question: Is there a relationship between the quantity sold and the revenue generated?
# quantity=data[:,6].astype(float)
# revenue=quantity*unit_price
# correlation=np.corrcoef(quantity,revenue)
# print(correlation)

# Business question: How do discounts affect the profit generated by the business?
revenue=quantity*unit_price
total_cost=quantity*cost_price
profit_without_discount=revenue-total_cost
total_profit_without_discount=np.sum(profit_without_discount)

discount_amount=revenue*discount
profit_with_discount=revenue-discount_amount-total_cost
total_profit_with_discount=np.sum(profit_with_discount)

profit_lost=total_profit_without_discount-total_profit_with_discount
profit_loss_percentage=profit_lost/total_profit_without_discount*100

print("profit without discount:", total_profit_without_discount)
print("profit after discount:", total_profit_with_discount)
print("profit lost due to discounts:", profit_lost)
print("percentage of profit lost:", profit_loss_percentage, "%")







