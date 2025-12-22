import mysql.connector

def get_longest_size_array(array_data, longest_data = None):
    if longest_data is None:
        size = len(array_data)
        longest_data = [0] * size

    # Initialize longest_data with header lengths
    counter = 0
    for data in array_data:
        data_len = len(data[0])
        longest_data[counter] = data_len
        counter += 1

    return longest_data

def get_longest_size_matrix(matrix_data, longest_data = None):
    if longest_data is None:
        size = len(matrix_data[0])
        longest_data = [0] * size

    # Initialize longest_data with header lengths
    for row in matrix_data:
        for counter, column in enumerate(row):
            column_len = len(str(column))
            longest_data[counter] = max(longest_data[counter], column_len)

    return longest_data

def format_string_matrix(data_matrix, format_strings):
    data_string = ""
    for row in data_matrix:
        data_string_row = ""
        for fmt, column in zip(format_strings, row):
            data_string_row += fmt.format(column) if column is not None else fmt.format("-")
        data_string += data_string_row + "\n"
    return data_string


def format_string_submatrix(data_array, format_strings, index):
    data_string = ""
    for counter, fmt in enumerate(format_strings):
        data_string += fmt.format(data_array[counter][index]) if data_array[counter][index] is not None else fmt.format("-")
    return data_string

def format_string_array(data_array, format_strings):
    data_string = ""
    for counter, fmt in enumerate(format_strings):
        data_string += fmt.format(data_array[counter]) if data_array[counter] is not None else fmt.format("-")
    return data_string

def get_table_names(cursor):
    cursor.execute("SHOW TABLES")
    tables = cursor.fetchall()
    table_names = [table[0] for table in tables]
    return table_names

def create_table(cursor, table_name, columns_data, if_not_exists = True):
    # Convert Python types to SQL types
    type_mapping = {
        int: "INT(10)",
        str: "VARCHAR(255)",
        float: "FLOAT",
        bool: "BOOLEAN",
        bytes: "BLOB"
    }
    
    # Process columns_data to convert Python types to SQL types
    processed_columns = []
    for col in columns_data:
        col_name = col[0]
        col_type = col[1]
        
        # If col_type is a Python type, convert it to SQL type
        if col_type in type_mapping:
            sql_type = type_mapping[col_type]
        else:
            # Assume it's already a SQL type string
            sql_type = col_type
        
        processed_columns.append((col_name, sql_type))
    
    columns_data = processed_columns
    columns_definition = ", ".join([f"{col[0]} {col[1]}" for col in columns_data])
    format_string = f"CREATE TABLE {'IF NOT EXISTS ' if if_not_exists else ''}{table_name} ({columns_definition})"
    cursor.execute(format_string)
    return cursor.rowcount

def update_data(cursor, table_name, update_clause, filter_clause = None):
    format_string = f"UPDATE {table_name} SET {update_clause}"
    if filter_clause is not None:
        format_string += f" WHERE {filter_clause}"
    cursor.execute(format_string)
    return cursor.rowcount

def delete_table(cursor, table_name):
    format_string = f"DROP TABLE IF EXISTS {table_name}"
    cursor.execute(format_string)
    return cursor.rowcount

def export_table(cursor, table_name, file_path):
    """Export table data to CSV file using Python (avoids secure-file-priv restriction)"""
    import csv
    cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()
    
    # Get column names
    cursor.execute(f"DESCRIBE {table_name}")
    headers = [column[0] for column in cursor.fetchall()]
    
    with open(file_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)  # Write headers
        writer.writerows(rows)    # Write data
    
    return len(rows)

def import_table(cursor, table_name, file_path):
    """Import data from CSV file using Python (avoids secure-file-priv restriction)"""
    import csv

    
    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        headers = next(reader)  # Read header row
        print("About to create table if not exists")
        columns_data = [(header, "TEXT") for header in headers]
        create_table(cursor, table_name, columns_data, if_not_exists=True)
        
        rows_inserted = 0
        placeholders = ', '.join(['%s'] * len(headers))
        query = f"INSERT INTO {table_name} ({', '.join(headers)}) VALUES ({placeholders})"
        
        for row in reader:
            cursor.execute(query, row)
            rows_inserted += 1
    
    return rows_inserted

def get_headers(cursor, table_name):
    cursor.execute(f"DESCRIBE {table_name}")
    headers = cursor.fetchall()
    return headers

def get_data(cursor, table_name, filter_clause = None, order_clause = None, limit_clause = None):
    format_string = f"SELECT * FROM {table_name}"
    if filter_clause is not None:
        if(type(filter_clause) == str):
            format_string += f" WHERE {filter_clause}"
    if order_clause is not None:
        if(type(order_clause) == str):
            format_string += f" ORDER BY {order_clause}"
        elif(type(order_clause) == list or type(order_clause) == tuple):
            format_string += f" ORDER BY {order_clause[0]} {order_clause[1]}"
        elif(type(order_clause) == dict):
            format_string += f" ORDER BY {order_clause['Condition']} {order_clause['Direction']}"
    if limit_clause is not None:
        if(type(limit_clause) == int):
            format_string += f" LIMIT {limit_clause}"
        elif(type(limit_clause) == list or type(limit_clause) == tuple):
            format_string += f" LIMIT {limit_clause[0]} OFFSET {limit_clause[1]}"
        elif(type(limit_clause) == dict):
            format_string += f" LIMIT {limit_clause['limit']} OFFSET {limit_clause['offset']}"
        else:
            raise ValueError("limit_clause must be an int, list, or tuple")
            
        
    cursor.execute(format_string)
    data_rows = cursor.fetchall()
    return data_rows

def insert_data(cursor, table_name, columns, values):
    columns_string = ", ".join(columns)
    placeholders = ", ".join(["%s"] * len(values))
    format_string = f"INSERT INTO {table_name} ({columns_string}) VALUES ({placeholders})"
    cursor.execute(format_string, values)
    return cursor.rowcount

def delete_data(cursor, table_name, filter_clause = None):
    format_string = f"DELETE FROM {table_name}"
    if filter_clause is not None:
        format_string += f" WHERE {filter_clause}"
    cursor.execute(format_string)
    return cursor.rowcount
    
    
def get_headers_names(cursor, table_name, columns = None):
    headers = get_headers(cursor, table_name)
    header_names = []
    if columns is not None:
        if(type(columns) == str):
            columns = [columns]
        for col in columns:
            for header in headers:
                if header[0] == col:
                    header_names.append(header[0])
                    break
    else:
        for header in headers:
            header_names.append(header[0])
    return header_names



def get_data_rows_filter(cursor, table_name, columns = None, filter_clause = None, order_clause = None, limit_clause = None):
    data_rows = get_data(cursor, table_name, filter_clause, order_clause, limit_clause)
    if columns is not None:
        if(type(columns) == str):
            columns = [columns]
        headers_names = get_headers_names(cursor, table_name, None)
        columns_indexes = []
        for col in columns:
            if col in headers_names:
                columns_indexes.append(headers_names.index(col))
        filtered_rows = []
        for row in data_rows:
            filtered_row = tuple(row[i] for i in columns_indexes)
            filtered_rows.append(filtered_row)
        data_rows = filtered_rows
    
    return data_rows


def get_data_rows(cursor, table_name, columns = None, order_clause = None, limit_clause = None):
    data_rows = get_data_rows_filter(cursor, table_name, columns, None, order_clause, limit_clause)
    return data_rows


def pretty_print_table(cursor, table_name, filter_clause = None, columns = None, order_clause = None, limit_clause = None):
    headers = get_headers_names(cursor, table_name, columns)
    data_rows = get_data_rows_filter(cursor, table_name, columns, filter_clause, order_clause, limit_clause) 

    print(f"\tformating table {table_name} data:")
    print("\t================================")
    longest_data = get_longest_size_array(headers)
    longest_data = get_longest_size_matrix(data_rows, longest_data)

    # Create format strings
    format_headers = ["\t{:<" + str(length + 2) + "}" for length in longest_data]
    format_spaces = ["-"*length for length in longest_data]
    header_string = format_string_array(headers, format_headers)
    space_string = format_string_array(format_spaces, format_headers)
    data_string = format_string_matrix(data_rows, format_headers)
    print(header_string)
    print(space_string)
    print(data_string)

print("")
print("================================")
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vyldram1!",
    database="mycoursedb"
)

myCursor = mydb.cursor()
print("Connection to MySQL server established.")
print("================================") 
#get headers and rows from students table

import_table(myCursor, "students", "students_export.csv")
print("Table imported and recreated")

tables = get_table_names(myCursor)
print(f"tables found: {len(tables)}")
print(tables)
insert_data(myCursor, "students", ["name", "email", "age"], ["New Student", "newstudent@example.com", 18])
insert_data(myCursor, "students", ["name", "email", "age"], ["Another Student", "anotherstudent@example.com", 19])
insert_data(myCursor, "students", ["name", "email", "age"], ["Third Student", "thirdstudent@example.com", 20])
delete_data(myCursor, "students", "usr_id > 5")
mydb.commit()

export_table(myCursor, "students", "students_export.csv")
print("Table exported successfully")
delete_table(myCursor, "students")
print("Table deleted")
mydb.commit()
import_table(myCursor, "students", "students_export.csv")
print("Table imported and recreated")
mydb.commit()
results = update_data(myCursor, "students", "age = age + 1", "usr_id > 2")
print(f"rows updated: {results}")
mydb.commit()

for table in tables:
    pretty_print_table(myCursor, table, "age > 10", ["name", "email", "age"], None, 10)
    print("================================")
    pretty_print_table(myCursor, table, "email LIKE 'J%' OR age > 20", ["usr_id", "name", "email", "age"], "age DESC", [2,2])

print("================================") 
mydb.close()


