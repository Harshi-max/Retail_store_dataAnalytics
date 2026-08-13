# 📊 Retail OLAP Dashboard using Python & Streamlit

A comprehensive **Retail Analytics & OLAP Dashboard** built with **Python, Streamlit, Pandas, and Plotly** to help retail managers transform raw sales data into actionable business insights.

## 🚀 Overview

This project provides an interactive dashboard for monitoring key retail business metrics and performing multidimensional analysis using **OLAP (Online Analytical Processing)** operations.

The dashboard enables users to analyze:

- Sales performance
- Revenue
- Customer satisfaction
- Inventory efficiency
- Employee performance
- Product performance

## ✨ Key Features

### 📈 Retail KPI Tracking

- 💰 **Revenue**
- 📦 **Total Units Sold**
- 🏆 **Best-Selling Products**
- 😊 **Customer Satisfaction (CSAT)**
- 📊 **Inventory Turnover**
- 👥 **Employee Performance**

### 🔍 OLAP Operations

The dashboard implements major OLAP operations:

- **Slice** – Analyze a specific subset of the dataset.
- **Dice** – Filter data using multiple dimensions.
- **Roll-up** – Aggregate detailed data into higher-level summaries.
- **Pivot** – View data from different analytical perspectives.

### 📊 Sales Trend Analysis

Interactive **Plotly** visualizations provide insights into:

- Sales trends
- Revenue trends
- Product performance
- Category performance
- Customer satisfaction
- Inventory metrics
- Employee performance

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| 🐍 Python | Core programming language |
| 🎈 Streamlit | Interactive dashboard UI |
| 🐼 Pandas | Data processing and analysis |
| 📈 Plotly Express | Interactive visualizations |

## 📂 Project Structure

```text
retail-olap-dashboard/
│
├── app.py                  # Main Streamlit application
├── data/
│   └── sales_data.csv      # Retail sales dataset
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
└── assets/                 # Dashboard screenshots/assets
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/retail-olap-dashboard.git
cd retail-olap-dashboard
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit Application

```bash
streamlit run app.py
```

## 📊 Key Insights

The dashboard helps retail managers identify:

- Top-performing products and categories
- Revenue and sales trends
- Customer satisfaction patterns
- Inventory performance
- Employee performance
- Business performance across different dimensions

## 🎯 Business Use Cases

- **Retail Managers** – Monitor overall business performance
- **Sales Teams** – Analyze product and sales trends
- **Operations Teams** – Track inventory and operational KPIs
- **Business Analysts** – Perform OLAP-based analysis
- **Management** – Make data-driven business decisions

## 🧮 OLAP Analysis Examples

### Slice

Analyze a specific subset of the dataset.

**Example:** Analyze sales for a specific region.

### Dice

Filter data using multiple dimensions.

**Example:** Analyze sales for a specific region, product category, and time period.

### Roll-up

Aggregate detailed data into higher-level summaries.

**Example:** Daily Sales → Monthly Sales → Yearly Sales

### Pivot

Change the perspective of the analysis.

**Example:** Compare product sales across different regions.

## 📈 Sample Analysis

The dashboard can answer questions such as:

- Which products generate the highest revenue?
- Which category has the highest number of units sold?
- How does revenue change over time?
- Which region has the best sales performance?
- What is the relationship between customer satisfaction and sales?
- Which products have the highest inventory turnover?

## 🔮 Future Enhancements

- [ ] Real-time sales data integration
- [ ] Predictive sales forecasting
- [ ] Customer segmentation
- [ ] Automated anomaly detection
- [ ] Database integration
- [ ] User authentication
- [ ] Role-based dashboards
- [ ] Export reports as PDF/Excel
- [ ] Docker containerization
- [ ] Cloud deployment

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch
3. Make your changes
4. Commit your changes
5. Push the branch
6. Create a Pull Request

## 📄 License

This project is created for educational and portfolio purposes.

## 👩‍💻 Author

**Harshitha Arava**
Built with ❤️ using **Python, Streamlit, Pandas, and Plotly**.
