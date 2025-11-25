from src.models.csvDataProvider import CSVDataProvider

def test_csv_data_provider(testDataPath):
    csv_file = testDataPath+"/employees2.csv"

    res = [
        {'name': 'Alex Ivanov', 'position': 'Backend Developer', 'completed_tasks': 45, 'performance': 4.8, 'skills': 'Python, Django, PostgreSQL, Docker', 'team': 'API Team', 'experience_years': 5},
        {'name': 'Maria Petrova', 'position': 'Frontend Developer', 'completed_tasks': 38, 'performance': 4.7, 'skills': 'React, TypeScript, Redux, CSS', 'team': 'Web Team', 'experience_years': 4},
        {'name': 'John Smith', 'position': 'Data Scientist', 'completed_tasks': 29, 'performance': 4.6, 'skills': 'Python, ML, SQL, Pandas', 'team': 'AI Team', 'experience_years': 3},
        {'name': 'Anna Lee', 'position': 'DevOps Engineer', 'completed_tasks': 52, 'performance': 4.9, 'skills': 'AWS, Kubernetes, Terraform, Ansible', 'team': 'Infrastructure Team', 'experience_years': 6},
        {'name': 'Mike Brown', 'position': 'QA Engineer', 'completed_tasks': 41, 'performance': 4.5, 'skills': 'Selenium, Jest, Cypress, Postman', 'team': 'Testing Team', 'experience_years': 4},
        {'name': 'Sarah Johnson', 'position': 'Fullstack Developer', 'completed_tasks': 47, 'performance': 4.7, 'skills': 'JavaScript, Node.js, React, MongoDB', 'team': 'Web Team', 'experience_years': 5}
    ]

    provider = CSVDataProvider(prepareDTO=lambda row: {
                "name": row["name"],
                "position": row["position"],
                "completed_tasks": int(row["completed_tasks"]),
                "performance": float(row["performance"]),
                "skills": row["skills"].split(", "),
                "team": row["team"],
                "experience_years": int(row["experience_years"])
            }, 
            paths=[csv_file])

    dtos = list(provider.getDTOs())
    for dto in dtos:
        dto['skills'] = ", ".join(dto['skills'])

    for i in range(len(res)):
        assert dtos[i] == res[i]