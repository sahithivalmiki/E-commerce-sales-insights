from flask import Flask, jsonify, request, send_file, render_template
import pandas as pd
from reportlab.pdfgen import canvas
import io

app = Flask(__name__)

# Load Data
df = pd.read_csv(r"C:\Users\meenu\OneDrive\Desktop\Ecommerce sales\data\ecommerce_simple_10k (1).csv")

# Keep required columns
df = df[['order_id','product','quantity','price','order_date','city','Months']]

# Clean price column
df['price'] = df['price'].str.replace('?','', regex=False)
df['price'] = df['price'].str.replace(',','', regex=False)
df['price'] = df['price'].astype(float)

# Convert date format
df['order_date'] = pd.to_datetime(df['order_date'], format='%d-%m-%Y')


# ---------------- KPI FUNCTION ----------------
def get_kpis():
    total_sales = round(df['price'].sum(), 2)
    total_orders = df['order_id'].nunique()
    aov = round(total_sales / total_orders, 2)
    return total_sales, total_orders, aov


# ---------------- ROUTES ----------------
@app.route('/')
def home():
    return render_template('index.html')


@app.route('/api/kpis')
def kpis():
    total_sales, total_orders, aov = get_kpis()
    return jsonify({
        'total_sales': total_sales,
        'total_orders': total_orders,
        'aov': aov
    })


@app.route('/api/monthly_sales')
def monthly_sales():
    m = df.groupby('Months')['price'].sum().reset_index()
    return jsonify(m.to_dict(orient='records'))


@app.route('/api/top_products')
def top_products():
    t = df.groupby('product')['price'].sum() \
          .sort_values(ascending=False) \
          .head(5).reset_index()
    return jsonify(t.to_dict(orient='records'))


@app.route('/api/generate_report')
def generate_report():
    start = request.args.get('start')
    end = request.args.get('end')

    filtered = df[(df['order_date'] >= start) &
                  (df['order_date'] <= end)]

    buffer = io.BytesIO()
    c = canvas.Canvas(buffer)

    c.drawString(50, 800, f"Sales Report {start} to {end}")

    y = 760
    for i, row in filtered.iterrows():
        c.drawString(50, y,
            f"{row['order_id']} | {row['product']} | {row['price']}")
        y -= 15

    c.save()
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name='report.pdf'
    )


if __name__ == '__main__':
    app.run(debug=True)
