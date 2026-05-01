import os
from google.genai import types
import subprocess


def run_python_file(working_directory, file_path, args=None):
    abs_file_path = os.path.abspath(working_directory)
    full_file_path = os.path.normpath(os.path.join(abs_file_path, file_path))
    # Will be True or False
    valid_file_path = os.path.commonpath([abs_file_path, full_file_path]) == abs_file_path
    
    try:
        if not valid_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not full_file_path.endswith(".py"): 
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", full_file_path]
        if args is not None: 
            command.extend(args)
        completed_command = subprocess.run(command, cwd=working_directory , capture_output=True, text=True, timeout=30)

        output_strings = []
        if completed_command.returncode != 0:
             output_strings.append(f"Process exited with code {completed_command.returncode}") 
        if not completed_command.stdout and not completed_command.stderr:
             output_strings.append("No output produced")
        else: 
            output_strings.append(f"STDOUT: {completed_command.stdout}")
            output_strings.append(f"STDERR: {completed_command.stderr}")
        
        return "\n".join(output_strings)


    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Appends file with a specified file path, and reading file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Appends file with a specified file path, and reading file"),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional args property for file"),
            
        },
    ),
)

