import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    full_working_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
    # Will be True or False
    valid_working_dir = os.path.commonpath([abs_working_dir, full_working_dir]) == abs_working_dir
    try:
        if valid_working_dir == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if os.path.isdir(full_working_dir) != True:
            return f'Error: "{directory}" is not a directory'
        list_dir = []
        for item in os.listdir(full_working_dir):
            item_path = os.path.join(full_working_dir, item)
            lines_dir = f"- {item}: file_size={os.path.getsize(item_path)} bytes, is_dir={os.path.isdir(item_path)}" 
            list_dir.append(lines_dir)
        return "\n".join(list_dir)
    except Exception as e:
        return f"Error: {e}"

    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
