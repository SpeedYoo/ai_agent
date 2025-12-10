import os
import subprocess
import sys
import shlex
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    full_path = os.path.abspath(os.path.join(working_directory, file_path))

    abs_working = os.path.abspath(working_directory)

    if not os.path.commonpath([abs_working, full_path]) == abs_working:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_path):
        return f'Error: File "{file_path}" not found.'
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        completed_process = subprocess.run([sys.executable, full_path] + args, capture_output=True, timeout=30)
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
    output_string = f"STDOUT: {completed_process.stdout} STDERR: {completed_process.stderr}"

    if completed_process.returncode != 0:
        output_string += f"Process exited with code {completed_process.returncode}"

    if len(output_string) == 0:
        return "No output produced"
    
    return output_string

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="run_python_file a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file_path",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="arguments",
            ),
        },
    ),
)