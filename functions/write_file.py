import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try: 
        full_path = os.path.abspath(os.path.join(working_directory, file_path))

        abs_working = os.path.abspath(working_directory)

        if not os.path.commonpath([abs_working, full_path]) == abs_working:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        with open(full_path, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{full_path}" ({len(content)} characters written)'
    except Exception as e:
        print(f"Error: {e}")

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="write a file, first argument is file_path, second is content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "content": types.Schema(
                type=types.Type.STRING,
                description="content",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file_path",
            ),
        },
    ),
)