🛒 Retail Sales Data Analysis using NumPy

A business-focused analysis of **5,000 retail transactions (2025)** using only Python and NumPy. The project answers 15 business questions on revenue, profit, products, categories, regions and the impact of discounts.

📌 Project Overview
Dataset -> dataset/retail_sales.csv
Records -> 5,000 transactions 
Period -> 1 Jan 2025 – 31 Dec 2025 
Tools -> Python, NumPy 
Script -> 02_sales_analysis.py

Columns: Order_ID, Date, Customer_ID, Product, Category, Region, Quantity, Unit_Price, Cost_Price, Discount, Payment_Mode

🎯 Objectives
- Load and explore a CSV dataset using NumPy only (np.genfromtxt)
- Handle missing values (blank Unit_Price and Region)
- Calculate revenue, cost and profit with vectorised operations
- Group data by product, category and region using boolean masking
- Find relationships (correlation) and the effect of discounts on profit

❓ Business Questions & Results
Business Question | Result |
| 1 | Total revenue | **₹69,75,95,170** |
| 2 | Total profit | **₹24,33,10,143** (margin ≈ 34.9%) |
| 3 | Total units sold | **27,820** |
| 4 | Average order value | **₹1,39,519** |
| 5 | Highest-revenue transaction | Order 1021 – Power Bank, ₹12,50,000 *(see data notes)* |
| 6 | Lowest-revenue transaction | Order 1134 – Router, ₹0 *(missing unit price)* |
| 7 | Top product by revenue | **Headphones** – ₹5,51,55,046 |
| 8 | Top product by profit | **Headphones** – ₹1,88,38,534 |
| 9 | Top category by revenue | **Electronics** – ₹32,33,24,456 |
| 10 | Category with highest profit margin | **Electronics** – 35.12% (Accessories 34.87%, Furniture 34.07%) |
| 11 | Top 5 products by revenue | Headphones, Printer, Desk Chair, Monitor, Office Table |
| 12 | Top region by revenue | **North** |
| 13 | Average revenue per transaction by region | North ₹1,43,778 · West ₹1,43,667 · East ₹1,38,122 · South ₹1,37,336 · Central ₹1,33,111 |
| 14 | Quantity vs revenue correlation | **0.55** (moderate positive) |
| 15 | Effect of discounts on profit | Profit falls from ₹24.33 Cr to ₹17.26 Cr, a **29.06% loss** |

💡 Key Insights
- Electronics is the biggest revenue and highest-margin category.
- Headphones is the best product on both revenue and profit.
- North leads in revenue and average transaction value among the named regions.
- Discounts cost about 29% of profit, so the discount policy deserves a review.
- Quantity and revenue are moderately correlated (0.55), so price differences matter too, not just volume.

🧠 NumPy Concepts Used
genfromtxt, slicing , astype, np.where , boolean masking ,np.sum,np.max/min,np.argmax/argmin ,np.argsort,np.unique,np.corrcoef.

 Future Improvements
- Clean duplicates, missing values and outliers before analysis
- Add monthly/quarterly trend analysis from the Date column
- Visualise results with Matplotlib
- Repeat the analysis in Pandas for comparison

 👩‍💻 Author
Rounak Kumari – Aspiring Data Analyst · [GitHub](https://github.com/rounakkumari-tech)
