import pytest
from app import app


@pytest.fixture
def fake_api():
    return app.test_client()


@pytest.fixture
def fake_stories():
    return [
        {
            "created_at": "Sun, 20 Mar 2022 08:43:21 GMT",
            "id": 1,
            "score": 4,
            "title": "Voters Overwhelmingly Back Community Broadband in Chicago and Denver",
            "updated_at": "Tue, 22 Mar 2022 14:58:45 GMT",
            "url": "https://www.vice.com/en/article/xgzxvz/voters-overwhelmingly-back-community-broadband-in-chicago-and-denver",
            "website": "vice.com"
        },
        {
            "created_at": "Wed, 16 Mar 2022 11:05:33 GMT",
            "id": 2,
            "score": 2,
            "title": "WHO warns that covid-19 vaccines do not prevent transmission of the virus",
            "updated_at": "Fri, 18 Mar 2022 13:20:47 GMT",
            "url": "https://www.reuters.com/business/healthcare-pharmaceuticals/who-covid-vaccines-transmission-2022-03-16/",
            "website": "reuters.com"
        },
        {
            "created_at": "Sat, 09 Apr 2022 09:11:52 GMT",
            "id": 3,
            "score": 1,
            "title": "Climate change is not causing more frequent hurricanes, NOAA study finds",
            "updated_at": "Mon, 11 Apr 2022 17:13:29 GMT",
            "url": "https://www.bbc.co.uk/news/science-environment-64912345",
            "website": "bbc.co.uk"
        },
        {
            "created_at": "Mon, 07 Feb 2022 06:21:19 GMT",
            "id": 4,
            "score": 5,
            "title": "Pfizers coronavirus vaccine is more than 90 percent effective in first analysis, company reports",
            "updated_at": "Wed, 09 Feb 2022 08:44:22 GMT",
            "url": "https://www.cnbc.com/2020/11/09/covid-vaccine-pfizer-drug-is-more-than-90percent-effective-in-preventing-infection.html",
            "website": "cnbc.com"
        },
        {
            "created_at": "Tue, 01 Mar 2022 12:31:45 GMT",
            "id": 5,
            "score": 3,
            "title": "Budget: Pensions to get boost as tax-free limit to rise",
            "updated_at": "Thu, 03 Mar 2022 15:29:58 GMT",
            "url": "https://www.bbc.co.uk/news/business-64949083",
            "website": "bbc.co.uk"
        },
        {
            "created_at": "Fri, 25 Mar 2022 10:22:36 GMT",
            "id": 6,
            "score": 4,
            "title": "Ukraine war: Zelensky honours unarmed soldier filmed being shot",
            "updated_at": "Sun, 27 Mar 2022 12:55:19 GMT",
            "url": "https://www.bbc.co.uk/news/world-europe-64938934",
            "website": "bbc.co.uk"
        },
        {
            "created_at": "Thu, 17 Mar 2022 09:28:42 GMT",
            "id": 7,
            "score": 5,
            "title": "Willow Project: US government approves Alaska oil and gas development",
            "updated_at": "Sat, 19 Mar 2022 11:34:53 GMT",
            "url": "https://www.bbc.co.uk/news/world-us-canada-64943603",
            "website": "bbc.co.uk"
        },
        {
            "created_at": "Wed, 23 Feb 2022 07:15:59 GMT",
            "id": 8,
            "score": 2,
            "title": "SVB and Signature Bank: How bad is US banking crisis and what does it mean?",
            "updated_at": "Fri, 25 Feb 2022 09:41:22 GMT",
            "url": "https://www.bbc.co.uk/news/business-64951630",
            "website": "bbc.co.uk"
        },
        {
            "created_at": "Sat, 26 Feb 2022 14:38:11 GMT",
            "id": 9,
            "score": 3,
            "title": "Aukus deal: Summit was projection of power and collaborative intent",
            "updated_at": "Mon, 28 Feb 2022 16:02:45 GMT",
            "url": "https://www.bbc.co.uk/news/uk-politics-64948535",
            "website": "bbc.co.uk"
        },
        {
            "created_at": "Thu, 24 Mar 2022 13:49:27 GMT",
            "id": 10,
            "score": 0,
            "title": "Global CO2 emissions hit record high in 2023 driven by fossil fuels, IEA says",
            "updated_at": "Sat, 26 Mar 2022 15:51:34 GMT",
            "url": "https://www.reuters.com/business/energy/global-co2-emissions-record-2023-iea-2022-03-24/",
            "website": "reuters.com"
        }
    ]
