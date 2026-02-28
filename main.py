from template import generate_readme

def main():
    print("Welcome to the README generator!")
    project_name = input("Enter your project name: ")
    description = input("Enter a brief description of your project: ")
    installation = input("Enter installation instructions: ")
    usage = input("Enter usage instructions: ")
    data = {
        "project_name": project_name,
        "description": description,
        "installation": installation,
        "usage": usage
    }
    readme_content = generate_readme(data)
    with open("README.md", "w") as file:
        file.write(readme_content)
if __name__ == "__main__":
    main()