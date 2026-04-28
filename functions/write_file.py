import os


def write_file(working_directory, file_path, content):
    abs_file_path = os.path.abspath(working_directory)
    full_file_path = os.path.normpath(os.path.join(abs_file_path, file_path))
    # Will be True or False
    valid_file_path = os.path.commonpath([abs_file_path, full_file_path]) == abs_file_path
    
    try:
        if valid_file_path == False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(full_file_path) == True:
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(full_file_path), exist_ok=True)
        with open(full_file_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as e:
        return f"Error: {e}"