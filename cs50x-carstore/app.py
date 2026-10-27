import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session, jsonify
from flask_session import Session
from tempfile import mkdtemp
from werkzeug.security import check_password_hash, generate_password_hash
from werkzeug.utils import secure_filename

from helpers import (
    apology,
    login_required,
    usd,
    is_valid_password,
    convert_pic,
    convert_blob,
)

# Configure application
app = Flask(__name__)

# Ensure templates are auto-reloaded
app.config["TEMPLATES_AUTO_RELOAD"] = True

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure image upload path and accepted formats
app.config["IMAGE_UPLOADS"] = "/workspaces/62968453/final-project/static/img/uploads"
app.config["ALLOWED_IMAGE_EXTENSIONS"] = ["PNG", "JPG", "JPEG", "GIF"]
app.config[
    "CONV_PICS"
] = "/workspaces/62968453/final-project/static/img/carpicss/carpic.jpg"

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///carstore.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/", methods=["GET", "POST"])
def index():
    """Show portfolio of cars"""
    # Get information from each car
    cars = db.execute("SELECT * FROM cars")

    # Search information for the dropdown
    brands = db.execute("SELECT DISTINCT brand FROM cars ORDER BY brand")
    models = db.execute("SELECT DISTINCT model FROM cars ORDER BY model")

    if request.method == "POST":
        # Get the form data from the search
        brand = request.form.get("brand")
        model = request.form.get("model")

        if brand != None:
            searchbrand = db.execute("SELECT * FROM cars WHERE brand = ?", brand)
            return render_template("searchbrand.html", searchbrand=searchbrand)

        if model != None:
            searchmodel = db.execute("SELECT * FROM cars WHERE model = ?", model)
            return render_template("searchmodel.html", searchmodel=searchmodel)

    return render_template("index.html", cars=cars, brands=brands, models=models)


@app.route("/add=<int:add_id>", methods=["GET"])
def add(add_id):
    """Create each individual add"""

    # Get all the add id's
    all_adds = db.execute("SELECT id FROM cars")

    # Set car_id the same number as the url id
    car_id = add_id

    # Fetch the blob picture data from SQL
    blob = db.execute("SELECT picture FROM cars WHERE id = ?", car_id)[0]["picture"]
    convert_blob(blob, app.config["CONV_PICS"])

    # https://stackoverflow.com/questions/3897499/check-if-value-already-exists-within-list-of-dictionaries
    if not any(d["id"] == car_id for d in all_adds):
        return apology("Car add not found", 404)

    else:
        car_add = db.execute("SELECT * FROM cars WHERE id = ?", car_id)
        user_id = car_add[0]["user_id"]

        user_info = db.execute("SELECT * FROM users WHERE id = ?", user_id)[0]
        print(f"\n{user_info}\n")

        return render_template("add.html", car_add=car_add, user_info=user_info)


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":

        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


# Check if the uploaded image file has the correct format
def allowed_image(filename):
    if not "." in filename:
        return False

    ext = filename.rsplit(".", 1)[1]

    if ext.upper() in app.config["ALLOWED_IMAGE_EXTENSIONS"]:
        return True
    else:
        return False


@app.route("/mycars", methods=["GET", "POST"])
@login_required
def mycars():
    """Information from my adds and sell car"""
    if request.method == "POST":

        # Access form data
        title = request.form.get("title")
        description = request.form.get("description")
        license_plate = request.form.get("licenseplate")
        milage = request.form.get("milage")
        brand = request.form.get("brand")
        model = request.form.get("model")
        year = request.form.get("year")
        color = request.form.get("color")
        price = request.form.get("price")

        # Upload image from the form to folder
        # https://www.youtube.com/watch?v=6WruncSoCdI
        if request.files:

            # Get the image data
            image = request.files["image"]

            # Check if the file has a name
            if image.filename == "":
                print("Image must have a filename")
                return redirect(request.url)

            # Check if the image format is acceptable
            if not allowed_image(image.filename):
                print("That image extension is not allowed")
                return redirect(request.url)

            else:
                # Check if the filename isn't dangerous
                filename = secure_filename(image.filename)

                # Save the image to the path provided
                image.save(os.path.join(app.config["IMAGE_UPLOADS"], filename))

                # Get the path of the image to upload to SQL
                relative_path = os.path.relpath(
                    os.path.join(app.config["IMAGE_UPLOADS"], filename)
                )

                # Read the local image to save on SQL
                photo = convert_pic(os.path.join(app.config["IMAGE_UPLOADS"], filename))

            db.execute(
                "INSERT INTO cars (title, description, license_plate, milage, brand, model, year, color, price, picture, user_id, relative_path) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                title,
                description,
                license_plate,
                milage,
                brand,
                model,
                year,
                color,
                price,
                photo,
                session["user_id"],
                relative_path,
            )

        return redirect("/mycars")

    # If request method = GET, fill my adds info
    else:
        # Load the data to show on the forms on variables
        carbrands = db.execute("SELECT * FROM brands ORDER BY id;")

        # Loads all the cars that the user owns
        usercars = db.execute(
            "SELECT * FROM cars WHERE user_id = ?", session["user_id"]
        )

    return render_template("mycars.html", carbrands=carbrands, usercars=usercars)


@app.route("/delete/<int:id>")
def delete(id):
    add_id = id
    db.execute("DELETE FROM cars WHERE id = ?", add_id)
    return redirect("/mycars")


# https://tutorial101.blogspot.com/2020/12/dependent-dropdown-with-search-box_25.html
# Cascading dropdown for models using brand_id
@app.route("/carmodel", methods=["POST", "GET"])
def carmodel():
    """Form information for when you select the car brand"""
    if request.method == "POST":
        category_id = request.form["category_id"]
        carmodel = db.execute(
            "SELECT * FROM models WHERE brand_id = ? GROUP BY model ORDER BY model ASC",
            category_id,
        )
        OutputArray = []
        for row in carmodel:
            outputObj = {"id": row["brand_id"], "name": row["model"]}
            OutputArray.append(outputObj)
    return jsonify(OutputArray)


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":

        # Access form data
        name = request.form.get("name")
        phone = request.form.get("phone")
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        # Check if the password is valid
        if not is_valid_password(password):
            return apology("Password didn't meet the criteria")

        # Generate a hash password using werkzeug
        hash = generate_password_hash(password)

        # If the confirmation is different from the password
        if password != confirmation:
            return apology("Passwords don't match")

        # Ensure user name was submitted
        if not username or not password or not confirmation:
            return apology("Must fill all the forms")

        # Include registration on database
        # Check if username already exists in the database
        try:
            db.execute(
                "INSERT INTO users (username, hash, name, phone) VALUES (?, ?, ?, ?)",
                username,
                hash,
                name,
                phone,
            )
            return redirect("/login")
        except:
            return apology("Username already registered")

    return render_template("register.html")
