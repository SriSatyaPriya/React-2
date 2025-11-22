from flask import Flask, request

app = Flask(_name_)

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if username == "admin" and password == "123":
        return "Login Successful!"
    else:
        return "Invalid Username or Password"

if _name_ == "_main_":
    app.run(debug=True)