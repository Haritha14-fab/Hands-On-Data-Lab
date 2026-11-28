from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

def create_charts(data, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    monthly = data.assign(Month=data["Order_Date"].dt.to_period("M").astype(str)).groupby("Month")["Revenue"].sum()
    monthly.plot(kind="line", marker="o", title="Monthly Revenue")
    plt.xlabel("Month"); plt.ylabel("Revenue"); plt.xticks(rotation=45); plt.tight_layout()
    plt.savefig(output_dir / "monthly_revenue.png", dpi=150); plt.close()

    data.groupby("Product")["Revenue"].sum().sort_values().plot(kind="barh", title="Revenue by Product")
    plt.xlabel("Revenue"); plt.tight_layout()
    plt.savefig(output_dir / "revenue_by_product.png", dpi=150); plt.close()

    sns.histplot(data["Revenue"], kde=True)
    plt.title("Order Revenue Distribution"); plt.xlabel("Revenue"); plt.tight_layout()
    plt.savefig(output_dir / "revenue_distribution.png", dpi=150); plt.close()

    sns.boxplot(x=data["Revenue"])
    plt.title("Revenue Outlier Check"); plt.tight_layout()
    plt.savefig(output_dir / "revenue_boxplot.png", dpi=150); plt.close()
