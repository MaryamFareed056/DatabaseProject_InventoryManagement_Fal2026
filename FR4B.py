#first connect pyqt and qtdesigner, when this button clicked perform this function. 
# then connect that function to mssql server!

# //use lab 1 and 2 for pyqt and qt designer and define your own functions. 
from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QPushButton, QComboBox, QLabel, QTableWidgetItem, QTableWidget, QHBoxLayout, QHeaderView
from PyQt6.QtWidgets import QTableWidget, QTableWidgetItem

# Importing essential modules
import sys
import pyodbc

# Replace these with your own database connection details
server = 'DESKTOP-7UU7FAM\SQLSERVERMARYAM'
database = 'Project_StockMart2'  # Name of your StockMart database
use_windows_authentication = True  # Set to True to use Windows Authentication
username = 'null'  # Specify a username if not using Windows Authentication
password = 'null'  # Specify a password if not using Windows Authentication

# Create the connection string based on the authentication method chosen
if use_windows_authentication:
    connection_string = f'DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE={database};Trusted_Connection=yes;'
else:
    connection_string = f'DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE={database};UID={username};PWD={password}'

# Establish a connection to the database
connection = pyodbc.connect(connection_string)

# Create a cursor to interact with the database
cursor = connection.cursor()

# books = [
# ["0201144719 9780201144710","An introduction to database systems","Database","Reference Book","True"],
# ["0805301453 9780805301458","Fundamentals of database systems","Database","Reference Book","False"],
# ["1571690867 9781571690869","Object oriented programming in Java","OOP","Text Book","False"],
# ["1842652478 9781842652473","Object oriented programming using C++","OOP","Text Book","False"],
# ["0070522618 9780070522619","Artificial intelligence","AI","Journal","False"],
# ["0865760047 9780865760042","The Handbook of artificial intelligence","AI","Journal","False"],
# ]

# category=["Database","OOP","AI"]
class UI(QtWidgets.QMainWindow):
    def __init__(self):

        """
        Initialize the  UI window of FR 4 screen C

        This constructor is called when an instance of the UI class is created.
        It performs the following tasks:
        1. Calls the constructor of the inherited class.
        2. Loads the user interface (UI) from the 'MainWindow.ui' file.
        3. Populates the 'CustDetails_tableWidget' with data.
        4. Connects the "Insert Order" button to the event handler for opening the master transaction form. ##see which to connect here - the proceed to checkout one!!
        

        Note:
        - The 'FR??.ui' file should exist and contain the required UI elements.

        Returns:
        None
        """

        # Call the inherited classes __init__ method
        super(UI, self).__init__() 
        # Load the .ui file
        uic.loadUi('FR2 screen 2D.ui', self)  #- this is actually screen 4C screen

        # populate the customer details
        self.CustDetails_tableWidget.setRowCount(0)
        # next step: populate with first 10 customers! - connect query!!!
        self.display_customer_details()

        # Customer Details Table Row selected
        self.CustDetails_tableWidget.itemSelectionChanged.connect(
        self.get_selected_customer_data)
    
        # Connect the search function with the search button.
        self.RegNewCust_pushButton.clicked.connect(self.register_new_customer)

        # Connect the view function with the view button.
        self.SearchExstCust_pushButton.clicked.connect(self.search_existing_customer)

        # Connect the delete function with the delete button.
        self.ProceedCheckOut_pushButton.clicked.connect(self.proceed_checkout)

        # Connect the close function with the close button.
        # self.pushButtonClose.clicked.connect(self.close) 
    
    def display_customer_details(self):
        """
        Populates the 'Customer Details' table with data from the ProjectStockMart database.

        This function connects to the ProjectStockMart database, retrieves customers data,
        and populates the 'CustDetails_tableWidget' widget with the fetched data. It also adjusts
        the column widths for better content display.

        Note:
        - Ensure that the 'CustDetails_tableWidget' widget is set up and available in the UI.
        - The database connection parameters (server, database, authentication) should
        be correctly configured.

        Returns:
        None
        """
        # TODO: Provide the  connection string to connect to the Northwind database
        connection = pyodbc.connect(
            connection_string
        )

        cursor = connection.cursor()

        # TODO: Write SQL query to fetch customers data
        cursor.execute("select TOP 10 CustomerFirstname, CustomerLastName, CustomerEmail, CustomerPhone from Customer")

        # Fetch all rows and populate the table
        for row_index, row_data in enumerate(cursor.fetchall()):
            self.CustDetails_tableWidget.insertRow(row_index)
            for col_index, cell_data in enumerate(row_data):
                item = QTableWidgetItem(str(cell_data))
                self.CustDetails_tableWidget.setItem(row_index, col_index, item)

        # Close the database connection
        connection.close()

        # Adjust content display
        header = self.CustDetails_tableWidget.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        ###?? see what to add here for better display of screens!

    def get_selected_customer_data(self):
        """
        Retrieve and display information of the selected customer.

        This function gets the index of the selected row in the customer table,
        retrieves the customer fullname, email and phone of the selected customer,
        and displays this information in the corresponding input fields. !! yes - the input fields!!

        Returns:
        None
        """
        # Get the index of the selected row
        selected_row = self.CustDetails_tableWidget.currentRow()
        if selected_row < 0:
            return
        # First Name
        FirstName = self.CustDetails_tableWidget.item(selected_row, 0).text()
        # Last Name
        LastName = self.CustDetails_tableWidget.item(selected_row, 1).text()
        # Email
        Email = self.CustDetails_tableWidget.item(selected_row, 2).text()
        # Phone
        Phone = self.CustDetails_tableWidget.item(selected_row, 3).text()

        #?? what is thissss????
        # # Set First Name
        # self.EmployeeID.setText(EmployeeID)
        # # Set Last Name
        # self.EmployeeName.setText(FirstName + " " + LastName) #the variable names above go into the brackets

        # Set First Name
        self.CustFirstName_lineEdit.setText(FirstName)
        # Set Last Name
        self.CustLastName_lineEdit.setText(LastName)
        # Set EMail
        self.CustEmail_lineEdit.setText(Email)
        # Set Phone
        self.CustPhone_lineEdit.setText(Phone) 

        # FLOW: WHEN SOMEONE SELECTS THE ROW MEANS THE NEXT STEP IS "PROCEED TO CHECKOUT"!!!

    def register_new_customer(self):

        #RETIREVE THE STUFF ENTERED IN EACH OF THE LINE EDITS 

        # CONNECT QUERY TO ADD IT TO THE DATABASE!!

        """
        Insert a new customer into the ProjectStockMart database based on user input.

        This function retrieves customer information from various input fields, such as
        Customer first and last name, email, phone. It constructs an SQL
        query with parameters to insert a new customer into the 'Customer' table of the
        ProjectStockMart database. After successfully inserting the customer, it retrieves the
        newly assigned Customer ID and displays it in a message box.

        Note:
        - Ensure that the relevant input fields are correctly configured in the UI.
        - The function assumes that the database connection is already established.

        Returns:
        None
        """
        # Get order information from input fields --these vars needed in cursor.execute??
        CustomerFirstName_var = self.CustFirstName_lineEdit.text()
        CustomerLastName_var = self.CustLastName_lineEdit.text()
        CustomerEmail_var = self.CustEmail_lineEdit.text()
        CustomerPhone_var = self.CustPhone_lineEdit.text()        

        # Stop if any field is empty
        if (CustomerFirstName_var.strip() == "" or CustomerLastName_var.strip() == ""
            or CustomerEmail_var.strip() == "" or CustomerPhone_var.strip() == ""):
            QtWidgets.QMessageBox.warning(self, "Missing Information", "Please fill in all fields.")
            return

        # TODO: Provide the  connection string to connect to the Northwind database
        connection = pyodbc.connect(
            connection_string
        )

        cursor = connection.cursor()

        # TODO: Write SQL query with parameters to insert order
        sql_query = """
        insert into Customer (CustomerFirstname, CustomerLastName, CustomerEmail, CustomerPhone)
        values(?, ?, ?, ?)  
        """

        #TODO: see which is correct this or the ?,?, ?, ? version??
        # insert into Customer (CustomerFirstname, CustomerLastName, CustomerEmail, CustomerPhone)
        #  values(CustomerFirstName_var, CustomerLastName_var, CustomerEmail_var, CustomerPhone_var)  
               

        # Execute the SQL query with parameter values
        cursor.execute(sql_query, (CustomerFirstName_var, CustomerLastName_var, CustomerEmail_var, CustomerPhone_var))
        connection.commit()

        #TODO: SEE IF U WANT TO KEEP THIS OR NOT?? -
        # # Retrieve the newly inserted CUSTOMER ID
        cursor.execute(sql_query, (CustomerFirstName_var, CustomerLastName_var, CustomerEmail_var, CustomerPhone_var))
        customer_id = cursor.fetchone()[0]
        connection.commit()

        QtWidgets.QMessageBox.information(
            self, "Customer Inserted", f"Customer ID: {customer_id} has been inserted successfully.")

        # Close the database connection
        connection.close()
        

    def search_existing_customer(self):


        # Get search criteria from input fields
        CustomerFirstName_var = self.CustFirstName_lineEdit.text()
        CustomerLastName_var = self.CustLastName_lineEdit.text()
        CustomerEmail_var = self.CustEmail_lineEdit.text()
        CustomerPhone_var = self.CustPhone_lineEdit.text()

        connection = pyodbc.connect(connection_string)
        cursor = connection.cursor()

        sql_query = """
        SELECT CustomerFirstname + ' ' + CustomerLastname AS [Cust. FullName],
               CustomerEmail,
               CustomerPhone
        FROM Customer
        WHERE (? = '' OR CustomerFirstname LIKE '%' + ? + '%')
          AND (? = '' OR CustomerLastname  LIKE '%' + ? + '%')
          AND (? = '' OR CustomerEmail     LIKE '%' + ? + '%')
          AND (? = '' OR CustomerPhone     LIKE '%' + ? + '%')
        
        """
        #TODO: #ORDER BY CustomerID -- keep this or not??

        cursor.execute(sql_query, (
            CustomerFirstName_var, CustomerFirstName_var,
            CustomerLastName_var, CustomerLastName_var,
            CustomerEmail_var, CustomerEmail_var,
            CustomerPhone_var, CustomerPhone_var))

        # Clear old rows, then fill the table with the results
        self.CustDetails_tableWidget.setRowCount(0)
        for row_index, row_data in enumerate(cursor.fetchall()):
            self.CustDetails_tableWidget.insertRow(row_index)
            for col_index, cell_data in enumerate(row_data):
                item = QTableWidgetItem(str(cell_data))
                self.CustDetails_tableWidget.setItem(row_index, col_index, item)

        connection.close()


    def proceed_checkout(self):
        """
        Opens the checkout wali screen FR ?? which screen?? form.

        This function is called when the "Proceed to CheckOut" button is clicked in the FR4B? screen. It creates and displays the master transaction form (Master class).

        Note:
        -connect with @sohaib's screens!!!

        Returns:
        None
        """
        self.checkout_screen = CheckoutScreen() #-- connect @sohaib's here!!
        # self.checkout_screen.show()



    # def search(self):     
    #     """
    #     Function to search and filter the booksTableWidget 
    #     based on user input from comboBox, lineEdit, radioButtons, and checkBox.
    #     """

        # # Get user input
        # selected_combo = self.comboBoxCategory.currentText()
        # # print("here 1", selected_combo)
        # selected_title = self.lineEditTitle.text()
        # # print("here 2", selected_title)
        # sel_radio_r = self.radioButtonRef.isChecked()
        # sel_radio_t = self.radioButtonTextbook.isChecked()
        # sel_radio_j = self.radioButtonJournal.isChecked()
        # issued = self.checkBoxIssued.isChecked()

        # which_radio = "r" if sel_radio_r else ("t" if sel_radio_t else "j")
        # print("which radio button ",which_radio )
        # print("issued: ", issued)
        # result = value1 if condition1 else (value2 if condition2 else value3)


    #     # Go through each row in the table
    #     for row in range(self.booksTableWidget.rowCount()):
    #         # Get values from the current row
    #         combo_compare = self.booksTableWidget.item(row, 2).text()
    #         # print("here 3", combo_compare)
    #         title_compare = self.booksTableWidget.item(row, 1).text()
    #         radio_compare = self.booksTableWidget.item(row, 3).text()
    #         issued_compare = self.booksTableWidget.item(row, 4).text()
    #         # print("here 4", title_compare)
    #         # print("here 5", issued_compare)
    #         # print("here 6", radio_compare)

    #         # Check if the user input and row data matches //understand syntax?
    #         combo_match = selected_combo in {"", combo_compare}  
            
    #         title_match = (selected_title in {"", title_compare}) or (selected_title.lower() in title_compare.lower() )
            
    #         # issued_match = True if issued == issued_compare else False
    #         # issued_match = (not issued) or (issued_compare.text() == "True")
    #         issued_match = (not self.checkBoxIssued.isChecked()) or (issued == True and issued_compare == "True") or (issued == False and issued_compare == "False")

    #         # variable = True if condition else False
            
    #         radio_match = False
    #         # Implement radio_match conditions below
    #         if (sel_radio_r == True and radio_compare == "Reference Book") or (sel_radio_t == True and radio_compare == "Text Book") or (sel_radio_j == True and radio_compare == "Journal"):
    #             radio_match = True

    #         # Show row if all conditions are satisfied, otherwise hide it
    #         print(combo_match, title_match , radio_match, issued_match)
    #         match = combo_match and title_match and radio_match and issued_match
    #         # self.booksTableWidget.setRowHidden(row, not match)

    #         if match:
    #             self.booksTableWidget.setRowHidden(row, False)
    #         else:
    #             self.booksTableWidget.setRowHidden(row, True)

    #     pass
    
    # def view(self):
    #     # Get the currently selected row
    #     curr_row = self.booksTableWidget.currentRow()

    #     if curr_row >= 0:
    #         # Extract values from the selected row
    #         isbn = self.booksTableWidget.item(curr_row,0).text()   
    #         title = self.booksTableWidget.item(curr_row,1).text()   
    #         cat = self.booksTableWidget.item(curr_row,2).text()      
    #         rad = self.booksTableWidget.item(curr_row,3).text()       
    #         issue = self.booksTableWidget.item(curr_row,4).text()   

    #         # Create AN INSTANCE OF THE VIEW FORM CLASSS and show the detailed view window
    #         self.view = ViewBook(self, isbn, title, cat, rad, issue)
    #         self.view.show()

    #         # Reset current selection
    #         self.booksTableWidget.setCurrentItem(None)
    #     else:
    #         # Show a warning if no row is selected
    #         QtWidgets.QMessageBox.critical(self, "Error", "You must select a row!")
            
    #     pass
        
    # def delete(self):
    #     # Get the currently selected row
    #     row_delete = self.booksTableWidget.currentRow()

    #     if row_delete >= 0:
    #         # Ask for confirmation before deleting
    #         confirmation = QtWidgets.QMessageBox.warning(self, "Confirmation Box", "Are you sure you want to delete this box?")

    #         # If user confirms, delete the row and set current item to None
    #         if confirmation == QtWidgets.QMessageBox.StandardButton.Yes:
    #             ...
    #             self.booksTableWidget.setCurrentItem(None)
    #     else:
    #         # Show warning if no row is selected
    #         QtWidgets.QMessageBox.critical(self, "Error", "You must select a row!")
    #     pass
    
    # def close(self):
    #     # Close the form
    #     super(UI, self).close()
    #     super(ViewBook, self).close()
    #     pass
            
 
class ViewBook(QtWidgets.QMainWindow):
    def __init__(self, isbn, title, cat, rad, issue):
        super(ViewBook, self).__init__()
        # Load the UI file
        uic.loadUi('view.ui', self)

        # Disable inputs (make them read-only)
        self.lineEdit.setDisabled(True)
        self.lineEdit_2.setDisabled(True)
        self.lineEdit_3.setDisabled(True)
        self.checkBox.setDisabled(True)
        self.radioButton_4.setDisabled(True)
        self.radioButton_5.setDisabled(True)
        self.radioButton_6.setDisabled(True)
        
        # Set values in fields
        self.lineEdit.setText(isbn)
        self.lineEdit_2.setText(title)
        self.lineEdit_3.setText(cat)
        print("hereee", issue)
       
        # Select the correct radio button
        if rad == "Reference Book":
            self.radioButton_4.setChecked(True)
        elif rad == "Text Book":
            self.radioButton_5.setChecked(True)
        elif rad == "Journal":
            self.radioButton_6.setChecked(True)

        # Set checkbox if issued
        if issue == "True":
            self.checkBox.setChecked(True)

        
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = UI()
    window.show()
    sys.exit(app.exec())
