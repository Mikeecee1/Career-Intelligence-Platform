

import pandas as pd

import src.transform.mapper_nhs


def test_build_job_document():

    row = {
        "job_reference": "12345",
        "job_title": "Data Engineer",
        "full_description": "Develop data pipelines",
        "employer": "Example NHS Trust",
        "department": "IT Department",
        "job_type": "Permanent",
        "working_pattern": "Full time",
        "json_salary_min": 40000,
        "json_salary_max": 50000,
        "pay_band": "Band 7",
        "pay_scheme": "Agenda for Change",
        "location": "Bristol",
        "json_address_postcode": "BS1 1AA",
        "json_lat": 51.4545,
        "json_lng": -2.5879,
        "json_date_posted": "2019-03-01",
        "json_closing_date": "2019-03-31",
        "scrape_dt": "2019-03-05",
    }

    document = src.transform.mapper_nhs.build_job_document(row)

    # Job
    assert document["job"]["id"] == "12345"
    assert document["job"]["title"] == "Data Engineer"
    assert document["job"]["description"] == "Develop data pipelines"
    assert document["job"]["requirements"] == []

    # Organisation
    assert document["organisation"]["name"] == "Example NHS Trust"
    assert document["organisation"]["department"] == "IT Department"

    # Employment
    assert document["employment"]["contract_type"] == "Permanent"
    assert document["employment"]["working_pattern"] == "Full time"
    assert document["employment"]["salary"]["minimum"] == 40000
    assert document["employment"]["salary"]["maximum"] == 50000
    assert document["employment"]["salary"]["pay_band"] == "Band 7"
    assert document["employment"]["salary"]["pay_scheme"] == "Agenda for Change"

    # Location
    assert document["location"]["town"] == "Bristol"
    assert document["location"]["postcode"] == "BS1 1AA"
    assert document["location"]["latitude"] == 51.4545
    assert document["location"]["longitude"] == -2.5879

    # Dates
    assert document["dates"]["published"] == "2019-03-01"
    assert document["dates"]["closing"] == "2019-03-31"

    # Metadata
    assert document["metadata"]["source"] == "NHS Jobs"
    assert document["metadata"]["dataset"] == "NHS Jobs March 2019"
    assert document["metadata"]["source_id"] == "12345"
    assert document["metadata"]["scrape_date"] == "2019-03-05"
    assert document["metadata"]["schema_version"] == 1


def test_missing_values():

    row = {
        "job_title": "Data Analyst",
        "employer": "Example NHS Trust",
    }

    document = src.transform.mapper_nhs.build_job_document(row)

    assert document["job"]["title"] == "Data Analyst"
    assert document["job"]["description"] is None
    assert document["employment"]["salary"]["minimum"] is None
    assert document["employment"]["salary"]["maximum"] is None
    assert document["location"]["postcode"] is None
    assert document["dates"]["closing"] is None


def test_build_documents():

    dataframe = pd.DataFrame([
        {
            "job_reference": "001",
            "job_title": "Developer",
            "employer": "Trust A",
        },
        {
            "job_reference": "002",
            "job_title": "Analyst",
            "employer": "Trust B",
        },
    ])

    documents = src.transform.mapper_nhs.build_documents(dataframe)

    assert len(documents) == 2
    assert documents[0]["job"]["title"] == "Developer"
    assert documents[1]["job"]["title"] == "Analyst"
    assert documents[0]["metadata"]["source"] == "NHS Jobs"
