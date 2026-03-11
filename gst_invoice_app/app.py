from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/receiver_form")
def receiver_form():
    return render_template("reciever.html")

@app.route("/generate_invoice", methods=["POST"])
def generate_invoice():
    # Get form data
    order_id = request.form.get("order_id", "")
    receiver_name = request.form.get("receiver_name", "")
    address = request.form.get("address", "")
    product_name = request.form.get("product_name", "")
    product_id = request.form.get("product_id", "")
    amount = float(request.form.get("amount", 0))
    gst_rate = float(request.form.get("gst", 0))
    email = request.form.get("email", "")
    phone = request.form.get("phone", "")

    # Calculate GST components
    gst_amount = round(amount * (gst_rate / 100), 2)
    cgst = round(gst_amount / 2, 2)
    sgst = round(gst_amount / 2, 2)
    total = round(amount + gst_amount, 2)

    # Owner information (static)
    owner = {
        "company_name": "D-tech Technologies",
        "product_name": "Software Service",
        "product_id": "DTX001",
        "billing_address": "Bengaluru, India",
        "gstin": "29ABCDE1234F2Z5"
    }

    data = {
        "order_id": order_id,
        "receiver_name": receiver_name,
        "address": address,
        "product_name": product_name,
        "product_id": product_id,
        "amount": amount,
        "gst_rate": gst_rate,
        "gst_amount": gst_amount,
        "cgst": cgst,
        "sgst": sgst,
        "total": total,
        "email": email,
        "phone": phone,
    }

    return render_template("invoice.html", data=data, owner=owner)

if __name__ == "__main__":
    # For development only - use Gunicorn in production
    app.run(debug=True)
    