import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


API_URL = "https://clinicaltrials.gov/api/v2/studies"

session = requests.Session()

retry_strategy = Retry(
    total=3,
    backoff_factor=1,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"]
)

session.mount(
    "https://",
    HTTPAdapter(max_retries=retry_strategy)
)


def fetch_trial(trial_id):
    response = session.get(
        f"{API_URL}/{trial_id}",
        timeout=30
    )
    response.raise_for_status()
    return response.json()


def search_trials(condition, page_size=100, page_token=None):
    params = {
        "query.cond": condition,
        "pageSize": page_size,
        "countTotal": "true"
    }

    if page_token:
        params["pageToken"] = page_token

    response = session.get(
        API_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()
    return response.json()


def extract_trial_data(data):
    protocol = data["protocolSection"]

    identification = protocol["identificationModule"]
    status = protocol.get("statusModule", {})
    sponsor = protocol.get("sponsorCollaboratorsModule", {})
    design = protocol.get("designModule", {})
    eligibility = protocol.get("eligibilityModule", {})
    location_module = protocol.get("contactsLocationsModule", {})
    intervention_module = protocol.get("armsInterventionsModule", {})

    locations = location_module.get("locations") or []
    interventions = intervention_module.get("interventions") or []

    return {
        "nct_id": identification["nctId"],
        "title": identification.get("officialTitle"),
        "status": status.get("overallStatus"),
        "why_stopped": status.get("whyStopped"),
        "start_date": status.get("startDateStruct", {}).get("date"),
        "completion_date": status.get("completionDateStruct", {}).get("date"),
        "last_updated": status.get("lastUpdatePostDateStruct", {}).get("date"),
        "first_posted": status.get("studyFirstPostDateStruct", {}).get("date"),
        "sponsor": sponsor.get("leadSponsor", {}).get("name"),
        "study_type": design.get("studyType"),
        "phases": design.get("phases"),
        "enrollment": design.get("enrollmentInfo", {}).get("count"),
        "enrollment_type": design.get("enrollmentInfo", {}).get("type"),
        "conditions": protocol.get("conditionsModule", {}).get("conditions"),
        "minimum_age": eligibility.get("minimumAge"),
        "maximum_age": eligibility.get("maximumAge"),
        "sex": eligibility.get("sex"),
        "eligibility_criteria": eligibility.get("eligibilityCriteria"),
        "location_count": len(locations),
        "locations": locations,
        "interventions": interventions,
        "start_date_type": status.get("startDateStruct", {}).get("type"),
        "completion_date_type": status.get("completionDateStruct", {}).get("type")
    }


def collect_trials(condition, max_pages=3, page_size=100):
    collected_trials = []
    page_token = None

    for page in range(max_pages):
        try:
            results = search_trials(
                condition,
                page_size,
                page_token
            )

        except requests.exceptions.RequestException as e:
            print(f"API error for {condition}: {e}")
            raise

        studies = results.get("studies", [])
        successful_count = 0

        for study in studies:
            try:
                record = extract_trial_data(study)
                record["search_condition"] = condition
                collected_trials.append(record)
                successful_count += 1

            except KeyError as e:
                print(f"Missing required field: {e}")

        print(
            f"Page {page + 1}: "
            f"Collected {successful_count}/{len(studies)} trials"
        )

        page_token = results.get("nextPageToken")

        if not page_token:
            break

    return collected_trials