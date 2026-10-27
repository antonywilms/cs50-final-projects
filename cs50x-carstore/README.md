# CarStore Marketplace

### Video Demo:  <https://youtu.be/PKo6ASq5nAA>

## Description:
In this project, a website to create adds to sell your car or to get in contact with another seller in order to buy one was created. In it, you can view different adds when you are logged in or not. In order to create a new add, you need to be logged in. The user can view all the adds that are live on the website on the main page and also open any add to view all the information related to the car on interest and the contact information of the seller.

## Website layout:
1. Carstore marketplace
2. My cars
3. Register
4. Login
5. Logout
### 1. Carstore marketplace
This page is divided into two sections: search and list of all cars being sold.
#### Search
The website offers the opportunity to search by brand or model any car that already has an add created.

Both brands and models are displayed on a dropdown list with a submit button that redirects the user to a page that shows all the adds that have their search query.
#### List
All the adds that are live on the website are displayed row by row with low level information, with the ability to ope the add to see the full add information.

### 2. My cars
This page is only displayed if logged in and is also divided into two sections, divided using a nav bar, one to display all the adds the user has and one to create a new add
#### My adds
On this page the user can see all the adds that he/she has posted with the option to open the add to show all the information or delete the add.
#### Sell
Here the user can  create a new add, where all the information of the car is inserted:
- Title
- Description
- License plate
- Milage
- Brand
- Model
- Year
- Color
- Price
- Picture

 The brand and model are displayed from a dependent dropdown list. After creating a new add, the user is redirected to 'my adds' page where his new add is displayed.

### 3. Register
The user can create a new account on this page, inserting:
- Name
- Username
- Phone number
- Password
- Confirm password

There is also a button to redirect the user to the login page if he/she already have an account. After the user creates a new account, he is redirected to the login page.

### 4. Login
If the user already have an account, he/she can log in using the login tab on the nav bar. Here the user must fill:
- Username
- Password

After login, the user is redirected the the carstore main page.

### 5. Logout
If the user wants to logout of the website, this button will remove him from the session and redirect to the website main page.


## Program files:
1. app.py
2. Templates folder
    - 2.1. layout.html
    - 2.2. index.html
    - 2.3. register.html
    - 2.4. login.html
    - 2.5. mycars.html
    - 2.6. add.html
    - 2.7. searchbrand.html
    - 2.8. searchmodel.html
    - 2.9. apology.html
3. Static folder
    - 3.1. favicon_io folder
    - 3.2. img folder
    - 3.3. SQL queries.sql
    - 3.4. styles.css
4. carinfos.csv
5. carstore.db
6. createtabes.py
7. helpers.py
8. README.md
9. requirements.txt

### 1. app.py
This file written on python is the main backend part of the application. It imports different libraries to use on the program and configure the session, formats, templates and database.

Every html page has its route and variants defined by this file. Each one will be explained on the template files.

Also included on this file is the logout function that clears the session from the current user and redirects the user to the index page '/'.


### 2. Templates folder
This folder contains all the files of the webpages that make the application.

#### 2.1. layout.html
This file is the base template for all other html files that make this application. It contains all bootstrap scripts and links, the link to the website icon, the definition of the main nav bar of the website and a division where all the content of each page will be displayed.

The page has some Flask functionalities that allows the other pages to include information on the following parameters:
- Title block
- Main block
- Script block

It also checks if the user have an active session or not.

#### 2.2. index.html
The index file defines the main page of the application, where the adds are displayed and a search bar is defined.
##### Search
The search block uses a nav bar to separate between the brand search and model search. The user can choose the brand and model to search from a dropdown that uses information from the cars table from the carstore.db SQL database, sent to the page throw Flask.
Each submits a form that than redirects the user to
- searchbrand.html
- searchmodel.html

depending on the search and displays all the adds with those search parameters.

On app.py, the index page is routed to "/" and accepts GET and POST methods. It gathers information from the brand or model search list provided by the user and search the cars table from the database to get all the adds from the search.

##### Add list
The list of adds block display different adds in rows. It uses Flask to send data from the SQL database to the html page. There is an option to open any add on a new page and see all the information of the car.

On app.py file, it only gets all the cars from the database and send it to the index.html file.

#### 2.3. register.html
This file creates the register page where the user provides his/her information to save on the database. All the data is sent via a form to app.py.

On app.py, the data is accessed using POST method and before it is saved on the users table in SQL, it:
- Checks the password using the "is_valid_password" function that is defined in helpers.py file. It checks if the password fills the following criteria:
    - No leading or trailing white spaces - so we strip them off;
    - Should be between 6 to 20 characters long;
    - Must exclude any of these, %;`<>\/{}[]+=?&,:'" and blank space;
    - Must have at least one number;
    - Must have at least one lowercase character;
    - Must have at least one uppercase character;
- Creates a hash for the password so that the password characters are not saved directly on SQL.
- Confirms that the password confirmation is the same as the password.
- Confirms that the user typed on all the forms

After all these checks, the new user is inserted into the users table in SQL and is redirected to the login page.

#### 2.4. login.html
This page simply sends a form with the username and password.

On app.py, first the session is cleared, than it checks if the forms were correctly filled. It than searches the users table on SQL database to check if the user exists and if the password is correct. Finally it assigns the session to the logged user and redirects the user to the index page "/".

#### 2.5. mycars.html
This page is divided in two sections, one that contains all the adds posted by the user and another to create a new add. Both are on a nav bar to separate these functionalities.
##### My Adds tab
On this tab, the user can see his/her adds with some top level information, open and also delete the add. The html file pulls data from app.py using Flask. This data is obtained from the cars table searching for all the cars posted by the current session user.

##### Sell tab
This tab is for the user to create a new add providing all the information from the car that he/she intends to sell.

The "Brand" select form pulls data from app.py file requested from the database to show all the brands of cars available. The "Model" select form is a dependent dropdown from the brands, and after the brand is selected, the models that appear are only those from that specific brand. This was done using Javascript by creating a script that checks the change on the "Brand" form, fetching the brand ID from the brands table on SQL, searching all models with this brand ID on the models table and displaying it on the "Model" select form. It also uses the '/carmodel' app route in app.py to fetch and select the models.

For the picture upload, the form is of 'file' format, it sends the data to app.py where a series of actions are performed:
- The data is saved on a variable;
- Check if the file has a name;
- Check if the image format is acceptable ("PNG", "JPG", "JPEG", "GIF");
- Check if the filename isn't dangerous;
- Save the image on a local folder;
- Get the path of the image saved to upload to SQL
- Run the 'convert_pic' function from helpers.py to add the picture on SQL

After this, all the information provided on the Sell tab are uploaded to the cars table on SQL database.

#### 2.6. add.html
This page is meant to show the complete information of the car being sold with a bigger picture and the contact information of the seller.

The URL displays the ID of the specific add, and every add has one. When the 'Open Add' button is clicked, the add ID is sent to app.py that fetches all the information related to this add and displays it on the add page. It also downloads the picture from the cars table from SQL database, convert and save it on a local folder to display it on the add page.

On the add page, the button 'Seller contact information' opens a modal that displays the name and phone number of the seller, both gathered from the users table using the user ID from the add.

#### 2.7. searchbrand.html
This page is opened when a search by brand is made on the index page. It shows all the current adds on the application that are from the searched brand.

App.py on the index function searches the cars table from the SQL database where the brand is the one provided by the user and sends all the data using Flask to the searchbrand.html page to show each result in rows.

#### 2.8. searchmodel.html
This page is opened when a search by model is made on the index page. It shows all the current adds on the application that are from the searched model.

App.py on the index function searches the cars table from the SQL database where the model is the one provided by the user and sends all the data using Flask to the searchmodel.html page to show each result in rows.

#### 2.9. apology.html
This page is copied from the CS50 finance problem, it shows different error messages when something on the website is not done correctly.


### 3. Static folder
This folder contains all the static files of the application.

#### 3.1. favicon_io folder
This folder contains all the icons that are used by different browsers.

#### 3.2. img folder
##### carpicss folder
This folder is the folder where the function 'convert_blob' defined in helpers.c and used in the '/add' app route in app.py saves the image to use on the add.

##### uploads folder
Here is where all the pictures uploaded on the 'sell' tab from '/mycars' is uploaded to.

#### 3.3. SQL queries.sql
This file is a file to assemble the SQL queries before inserting them on the actual program. This file is not used by any program.

#### 3.4. styles.css
Here the style for the html pages is defined, although most styles were used directly from the Bootstrap library.

### 4. carinfos.csv
This CSV file is where all the brands, models and years for each car is listed. It is used on the createtables.py program to create the 'brands' and 'models' tables on the carstore.db database.

### 5. carstore.db
This is the database for the whole application, it is separated in 4 different tables:
1. brands
    - id
    - make
2. models
    - model_id
    - brand_id (connected to brands(id))
    - model
    - year
3. users
    - id
    - username
    - hash
    - phone
    - name
3. cars
    - id
    - title
    - description
    - license_plate
    - milage
    - brand
    - model
    - year
    - color
    - price
    - picture
    - user_id (connected to users(id))
    - date
    - relative_path

Some table components are linked to other tables to connect everything.

### 6. createtabes.py
This file was made to create the 'brands' and 'models' tables on the carstore.db database. It opens the database, creates both tables, reads the carinfos.csv file and insert all the data on the tables.

### 7. helpers.py
Here are the additional functions to complement the app.py file.
- apology
    - Render message as an apology to user.
- login_required
    - Decorate routes to require login.
- usd
    - Format value as USD.
- is_valid_password
    - Checks all the requirements for the password.
- convert_pic
    - Read the image from the local folder to a variable.
- convert_blob
    - Function to convert binary format to images.

### 8. README.md
File created the specify the functionality of every file and feature of the application.

### 9. requirements.txt
The requirements txt is a file listing all the dependencies for a specific Python project.