# Motorcycle Service List
#### Video Demo:  <https://youtu.be/IpI4Uh48TMc>

#### Description: Program to tell the owner what maintenance should be done given the current milage of the motorcycle. The main function will open a CSV file to import data from the motorcycle manufacturer, request data from the user via function calls, create a table to interact with the user via terminal window and create the final PDF file with the list of components that need service.


### _class_ project.PDF(orientation='P', unit='mm', format='A4')
Bases: `FPDF`

PDF Generation class


* **Parameters**

    **FPDF** (*class*) – inherited class from library



#### header()
Create the header of the PDF file


#### improved_table(headings, rows, col_widths=(30, 75, 75))
Create the content of the table of the PDF file


* **Parameters**


    * **headings** (*list*) – the headers list for the table


    * **rows** (*list*) – the data for the table


    * **col_widths** (*tuple**, **optional*) – width of the columns of the table, defaults to (30, 75, 75)



### project.main()
The main function will request data from the user for the current milage and milage of the last service done on the motorcycle. It calls a function to check the input from the user. It than reads a CSV file with the service information from the manufacturer and calls a function to check what service should be done with the input from the user. It creates a table for the user to check the service list and asks if any service has been done recently, if so, another function is called and the selected services are removed from the list.
Finally it prints out a PDF file that can be used by the user to take to the service shop.



### project.check_if_maintenance(milage, maint_milage, component)
Check if the maintenance for a specific component is required and
will return True if the it is, and False if it is not.


* **Parameters**


    * **milage** (*int*) – number of miles the motorcycle has


    * **maint_milage** (*int*) – the last time the motorcycle was maintained


    * **component** (*str*) – the CSV row of a given component



* **Returns**

    True or False in case the component needs maintenance or not



* **Return type**

    bool



### project.get_input(milage, maint_milage)
Function will get the input from the user and return an integer
milage and maintenance milage to be used by the main function.
If the input is invalid the system will exit.


* **Parameters**


    * **milage** (*str*) – string inputted by the user of the current milage


    * **maint_milage** (`str`) – string inputted by the user of the last time


the motorcycle was mainteined
:type maint_milage: str
:return: the milage and maint_milage as integers
:rtype: int, int


### project.remove_items(items, index)
Remove the items that have already been serviced by the user from the
list of items that require maintenance


* **Parameters**


    * **items** (*list*) – list of components that are listed for maintenance


    * **index** (*list*) – list of items that should be removed from the list of components



* **Returns**

    an updated list of items without the items that the user selected



* **Return type**

    list
