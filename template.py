def generate_readme(data: dict) -> str:
    return f"""# {data['project_name']}

{data['description']}

```bash
{data['installation']}
{data['usage']}
"""