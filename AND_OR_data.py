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

def get_headers(cursor, table_name):
    cursor.execute(f"DESCRIBE {table_name}")
    headers = cursor.fetchall()
    return headers

def get_data(cursor, table_name, filter_clause = None):
    format_string = f"SELECT * FROM {table_name}"
    if filter_clause is not None:
        format_string += f" WHERE {filter_clause}"
    cursor.execute(format_string)
    data_rows = cursor.fetchall()
    return data_rows
    
    
def get_headers_names(cursor, table_name, columns = None):
    headers = get_headers(cursor, table_name)
    header_names = []
    if columns is not None:
        for col in columns:
            for header in headers:
                if header[0] == col:
                    header_names.append(header[0])
                    break
    else:
        for header in headers:
            header_names.append(header[0])
    return header_names



def get_data_rows_filter(cursor, table_name, columns = None, filter_clause = None):
    data_rows = get_data(cursor, table_name, filter_clause)
    if columns is not None:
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


def get_data_rows(cursor, table_name, columns = None):
    data_rows = get_data_rows_filter(cursor, table_name, columns, None)
    return data_rows


def pretty_print_table(cursor, table_name, filter_clause = None, columns = None):
    headers = get_headers_names(cursor, table_name, columns)
    data_rows = get_data_rows_filter(cursor, table_name, columns, filter_clause) 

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
tables = get_table_names(myCursor)

print(f"tables found: {len(tables)}")
print(tables)

for table in tables:
    pretty_print_table(myCursor, table, "age > 10", ["name", "email", "age"])
    print("================================")
    pretty_print_table(myCursor, table, "email LIKE 'J%' OR age > 20", ["usr_id", "name", "email", "age"])

print("================================") 
mydb.close()


