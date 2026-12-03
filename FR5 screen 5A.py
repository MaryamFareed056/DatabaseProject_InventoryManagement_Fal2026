# Search Productt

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

class UI(QtWidgets.QWidget):
    def __init__(self):

        """
        Initialize the  UI window of FR 5 screen A

        This constructor is called when an instance of the UI class is created.
        It performs the following tasks:
        1. Calls the constructor of the inherited class.
        2. Loads the user interface (UI) from the 'MainWindow.ui' file.
        3. Populates the 'CustDetails_tableWidget' with data.
        4. Connects the "Insert Order" button to the event handler for opening the master transaction form. ##see which to connect here - the proceed to checkout one!!
        

        Note:
        - The 'FR5 screen 5A.ui' file should exist and contain the required UI elements.

        Returns:
        None
        """

        # Call the inherited classes __init__ method
        super(UI, self).__init__() 
        # Load the .ui file
        uic.loadUi('FR5 screen 5A.ui', self) 

        # populate the customer details
        self.ProductDetails_tableWidget.setRowCount(0)
        # next step: populate with first 10 customers! - connect query!!!
        self.display_product_details()

        # Connect the search function with the search button.
        self.SearchProduct_pushButton.clicked.connect(self.search_product_hence_filter_table)


    def display_product_details(self):
        """
        Populates the 'Product Details' table with data from the ProjectStockMart database.

        This function connects to the ProjectStockMart database, retrieves products data,
        and populates the 'ProductDetails_tableWidget' widget with the fetched data. It also adjusts
        the column widths for better content display.

        Note:
        - Ensure that the 'ProductDetails_tableWidget' widget is set up and available in the UI.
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
        cursor.execute("""
                SELECT TOP 10 P.ProductName, 
                P.UnitPrice AS Price, 
                CASE  
                        WHEN P.UnitsinStock = 0 THEN 'Out of Stock' 
                        WHEN P.UnitsinStock <= P.MinimumStockLevel THEN 'Low Stock' 
                        ELSE 'In Stock' 
                END AS StockStatus,  
                L.Floor,  
                L.Aisle AS [Aisle Number],  
                L.Rack AS [Rack Number],  
                L.ShelfNumber 

            FROM Product P 
            INNER JOIN Category C ON P.CategoryID = C.CategoryID 
            INNER JOIN Location L ON L.ProductID = P.ProductID  
            ORDER BY P.productname

        """ 
        )

        # Fetch all rows and populate the table
        for row_index, row_data in enumerate(cursor.fetchall()):
            self.ProductDetails_tableWidget.insertRow(row_index)
            for col_index, cell_data in enumerate(row_data):
                item = QTableWidgetItem(str(cell_data))
                self.ProductDetails_tableWidget.setItem(row_index, col_index, item)

        # Close the database connection
        connection.close()

        # Adjust content display
        header = self.ProductDetails_tableWidget.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(6, QHeaderView.ResizeMode.ResizeToContents)
        ###?? see what to add here for better display of screens!
    
    
    def search_product_hence_filter_table(self):
        """
        Returns:
        None
        """
        # TODO: Provide the  connection string to connect to the Northwind database
        connection = pyodbc.connect(
            connection_string
        )

        cursor = connection.cursor()

        search_bar_entry = self.Search_lineEdit.text().strip()

        sql_query = """
        select P.ProductName, 
            P.UnitPrice AS Price, 
            CASE  
                    WHEN P.UnitsinStock = 0 THEN 'Out of Stock' 
                    WHEN P.UnitsinStock <= P.MinimumStockLevel THEN 'Low Stock' 
                    ELSE 'In Stock' 
            END AS StockStatus,  
            L.Floor,  
            L.Aisle AS [Aisle Number],  
            L.Rack AS [Rack Number],  
            L.ShelfNumber 

        FROM Product P 
        INNER JOIN Category C ON P.CategoryID = C.CategoryID 
        INNER JOIN Location L ON L.ProductID = P.ProductID 
        WHERE P.Productname LIKE '%' + ? + '%' 
                OR C.categoryname LIKE '%' + ? + '%' 
        ORDER BY P.productname
        
        """
        cursor.execute(sql_query, (
            search_bar_entry, search_bar_entry))

        # Clear old rows, then fill the table with the results
        self.ProductDetails_tableWidget.setRowCount(0)
        for row_index, row_data in enumerate(cursor.fetchall()):
            self.ProductDetails_tableWidget.insertRow(row_index)
            for col_index, cell_data in enumerate(row_data):
                item = QTableWidgetItem(str(cell_data))
                self.ProductDetails_tableWidget.setItem(row_index, col_index, item)

        connection.close()


    
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = UI()
    window.show()
    sys.exit(app.exec())
