import os
from google.genai import types
from config import MAX_CHARS

def get_file_content(working_directory, file_path="."):
    abs_file_path = os.path.abspath(working_directory)
    full_file_path = os.path.normpath(os.path.join(abs_file_path, file_path))
    # Will be True or False
    valid_file_path = os.path.commonpath([abs_file_path, full_file_path]) == abs_file_path
    
    try:
        if valid_file_path == False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(full_file_path) != True:
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(full_file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                file_content_string += f'[...File "{full_file_path}" truncated at {MAX_CHARS} characters]'
            return file_content_string



    except Exception as e:
        return f"Error: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Path to the file to read, relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Reads files with a specified file path relative to the working directory, providing file content (with max. Chars count)",
            ),
        },
    ),
)
