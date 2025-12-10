import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        full_path = os.path.abspath(os.path.join(working_directory, file_path))

        # ensure full_path is inside the working directory
        abs_working = os.path.abspath(working_directory)
        if not os.path.commonpath([abs_working, full_path]) == abs_working:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(full_path, "r") as f:
            file_content_string = f.read()

            if len(file_content_string) > MAX_CHARS:
                file_content_string = file_content_string[0:MAX_CHARS]
                file_content_string += f'[...File "{full_path}" truncated at {MAX_CHARS} characters]'

        return file_content_string
    
    except Exception as e:
        return f"Error: {e}"
    

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="get content of a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file_path",
            ),
        },
    ),
)
