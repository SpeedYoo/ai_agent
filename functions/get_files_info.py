import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.abspath(os.path.join(working_directory, directory)) 

        if not working_directory in full_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if not os.path.isdir(full_path):
            return f'Error: "{directory}" is not a directory'

        dir_list = os.listdir(full_path)

        files_info = f"Result for {'current' if directory == '.' else directory} directory:\n"

        for item in dir_list:
            files_info += f"\t- {item}: file_size={os.path.getsize(os.path.join(full_path,item))} bytes, is_dir={os.path.isdir(os.path.join(full_path,item))}\n"

        return files_info
    
    except Exception as e:
        return "Error: {e}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

