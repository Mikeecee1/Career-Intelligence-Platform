
import pandas as pd

import src.transform.mapper_reed


def test_build_job_document():

    row = {
        "job_title": "Data Engineer",
        "job_description": "Develop data pipelines",
        "job_requirements": "Python, SQL, AWS",
        "company_name": "Example Ltd",
        "job_type": "Permanent",
        "salary_offered": "£40,000 - £50,000",
        "city": "Bristol",
        "post_date": "2025-10-01",
    }

    document = src.transform.mapper_reed.build_job_document(row)

    assert document["job"]["title"] == "Data Engineer"
    assert document["organisation"]["name"] == "Example Ltd"
    assert document["employment"]["contract_type"] == "Permanent"
    assert document["location"]["town"] == "Bristol"
    assert document["dates"]["published"] == "2025-10-01"
    assert document["metadata"]["source"] == "Reed"


def test_get_requirements():

    row = {"job_requirements": "Python, SQL, AWS"}

    result = src.transform.mapper_reed.get_requirements(row)

    assert result == ["Python, SQL, AWS"]


def test_missing_requirements():

    row = {"job_requirements": None}

    result = src.transform.mapper_reed.get_requirements(row)

    assert result == []


def test_build_documents():

    dataframe = pd.DataFrame([
        {"job_title": "Developer"},
        {"job_title": "Analyst"},
    ])

    documents = src.transform.mapper_reed.build_documents(dataframe)

    assert len(documents) == 2
    assert documents[0]["job"]["title"] == "Developer"
    assert documents[1]["job"]["title"] == "Analyst"
