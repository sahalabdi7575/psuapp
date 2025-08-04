from flask import Flask,render_template,request,redirect,url_for
app=Flask(__name__)


@app.route('/')
def index():
    return render_template("index.html")
@app.route('/about/')
def about():
    return render_template("about.html")
@app.route('/contact/')
def contact():
    return render_template("contact.html")
students_list=[]
@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form.get("name")
        if name:
            students_list.append(name)
            return redirect(url_for("add"))
    return render_template("add.html", students=students_list)

users_info = []
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        phone = request.form.get("phone")

        if name and email and phone:
            users_info.append({
                "name": name,
                "email": email,
                "phone": phone
            })
         
    return render_template("register.html", users=users_info)
    

if __name__=="__main__":
    app.run(debug=True)