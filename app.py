from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        phone = request.form.get("phone")

        print("New Submission:")
        print("Name:", name)
        print("Email:", email)
        print("Phone:", phone)

        return "Thank you! Your form was submitted."

    return """
    <h2>Contact Information Form</h2>
    <form method="POST">
        Name: <input name="name" required><br><br>
        Email: <input name="email" type="email" required><br><br>
        Phone: <input name="phone" required><br><br>
        <button type="submit">Submit</button>
    </form>
    """

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)