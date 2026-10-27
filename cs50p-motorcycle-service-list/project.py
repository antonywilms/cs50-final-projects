import sys
import csv
from tabulate import tabulate
from fpdf import FPDF


class PDF(FPDF):
    """PDF Generation class

    :param FPDF: inherited class from library
    :type FPDF: class
    """
    def header(self):
        """Create the header of the PDF file
        """
        # Setting font: helvetica bold 15
        self.set_font("helvetica", "B", 15)
        # Moving cursor to the right:
        self.cell(80)
        # Printing title:
        self.cell(30, 10, "Service required", border=0, align="C")
        # Performing a line break:
        self.ln(20)

    def improved_table(self, headings, rows, col_widths=(30, 75, 75)):
        """Create the content of the table of the PDF file

        :param headings: the headers list for the table
        :type headings: list
        :param rows: the data for the table
        :type rows: list
        :param col_widths: width of the columns of the table, defaults to (30, 75, 75)
        :type col_widths: tuple, optional
        """
        for col_width, heading in zip(col_widths, headings):
            self.cell(col_width, 7, heading, border=1, align="C")
        self.ln()
        for row in rows:
            self.cell(col_widths[0], 6, row[0], border="LR")
            self.cell(col_widths[1], 6, row[1], border="LR")
            self.cell(col_widths[2], 6, row[2], border="LR")
            self.ln()
        # Closure line:
        self.cell(sum(col_widths), 0, "", border="T")


def main():
    """Program to tell the owner what maintenance should be done given the current milage of the motorcycle.
    The function will open a CSV file to import data, request data from the user via other function calls,
    create a table to interact with the user via terminal window and create the final PDF file
    """
    print(
        "This program will inform you of what maintenance you should do in your motorcycle\n"
    )

    # Get the current milage
    input1 = input("What is current milage of your motorcycle: ")

    # Check the milage of the last maintenance
    input2 = input("What was the milage when the last maintenance was done: ")

    milage, maint_milage = get_input(input1, input2)
    print()

    items = []
    index = 1
    # Import the CSV file
    with open("superbike_maintenance.csv", "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if check_if_maintenance(milage, maint_milage, row):
                items.append(
                    {
                        "Index": str(index),
                        "Item": row["Item"],
                        "Operation": row["Operation"],
                    }
                )
                index += 1

    # Print the results on a table
    print(tabulate(items, headers="keys", tablefmt="github"))
    print()

    # Check if the user already made any maintenance on the listed items
    yes_choices = ["yes", "y"]
    no_choices = ["no", "n"]

    while True:
        user_input = input(
            "Have you recently done any maintenance to the selected items (yes/no): "
        )

        if user_input.lower() in yes_choices:
            index = input("What item index have you serviced: ").split(", ")
            # Check if the selected items are listed
            if not any(item["Index"] in index for item in items):
                sys.exit("Index chosen not in list, usage: 1, 3, 5")

            items = remove_items(items, index)
            break
        elif user_input.lower() in no_choices:
            break
        else:
            print("Type yes or no")
            continue

    # Correct the index for every item on the list
    index = 1
    for item in items:
        item["Index"] = index
        index += 1

    # Generate the PDF
    data = []
    # Set the column names for the table
    col_names = sorted(set().union(*(d.keys() for d in items)))
    # Transform list of dicts into list of lists for the values of the table
    for row in items:
        data.append([str(row["Index"]), row["Item"], row["Operation"]])
    pdf = PDF()
    pdf.set_font("helvetica", size=14)
    pdf.add_page()
    pdf.improved_table(col_names, data)
    pdf.output("output.pdf")


def get_input(milage: str, maint_milage: str):
    """Function will get the input from the user and return an integer
    milage and maintenance milage to be used by the main function.
    If the input is invalid the system will exit.

    :param milage: string inputted by the user of the current milage
    :type milage: str
    :param maint_milage: string inputted by the user of the last time
    the motorcycle was mainteined
    :type maint_milage: str
    :return: the milage and maint_milage as integers
    :rtype: int, int
    """
    if milage.isdigit() and maint_milage.isdigit():
        return int(milage), int(maint_milage)

    else:
        raise SystemExit("Please provide a number for the milage and maintenance milage")


def check_if_maintenance(milage, maint_milage, component):
    """Check if the maintenance for a specific component is required and
    will return True if the it is, and False if it is not.

    :param milage: number of miles the motorcycle has
    :type milage: int
    :param maint_milage: the last time the motorcycle was maintained
    :type maint_milage: int
    :param component: the CSV row of a given component
    :type component: str
    :return: True or False in case the component needs maintenance or not
    :rtype: bool
    """
    if milage - maint_milage > milage % int(component["Interval"]):
        return True
    else:
        return False


def remove_items(items, index):
    """Remove the items that have already been serviced by the user from the
    list of items that require maintenance

    :param items: list of components that are listed for maintenance
    :type items: list
    :param index: list of items that should be removed from the list of components
    :type index: list
    :return: an updated list of items without the items that the user selected
    :rtype: list
    """
    # using list comprehension to delete dictionary in list
    return [item for item in items if not (str(item["Index"]) in index)]


if __name__ == "__main__":
    main()
