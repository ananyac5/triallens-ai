import requests


def fetch_trial(trial_id):
    url = f"https://clinicaltrials.gov/api/v2/studies/{trial_id}"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response.json()

def search_trials(condition, page_size=10, page_token=None):
    url = "https://clinicaltrials.gov/api/v2/studies"

    params = {
        "query.cond": condition,
        "pageSize": page_size,
        "countTotal": "true"
    }

    if page_token is not None:
        params["pageToken"] = page_token

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    return response.json()

def extract_trial_data(data):
    # Access clinical trial modules
    # Access clinical trial modules safely
    protocol = data["protocolSection"]
    identification = protocol["identificationModule"]
    status = protocol.get("statusModule", {})
    sponsor_module = protocol.get("sponsorCollaboratorsModule", {})
    design = protocol.get("designModule", {})
    eligibility = protocol.get("eligibilityModule", {})
    location_module = protocol.get("contactsLocationsModule", {})

    # Retrieve study locations
    locations = location_module.get("locations", [])

    # Create a structured clinical trial record
    trial_record = {
        "nct_id": identification["nctId"],
        "title": identification.get("officialTitle"),
        "status": status.get("overallStatus"),
        "why_stopped": status.get("whyStopped"),
        "start_date": status.get("startDateStruct", {}).get("date"),
        "completion_date": status.get("completionDateStruct", {}).get("date"),
        "last_updated": status.get("lastUpdatePostDateStruct", {}).get("date"),
        "first_posted": status.get("studyFirstPostDateStruct", {}).get("date"),
        "sponsor": sponsor_module.get("leadSponsor", {}).get("name"),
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
        "locations": locations
    }

    return trial_record

def collect_trials(condition, max_pages=3, page_size=10):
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
            print(f"API error for {condition}, page {page + 1}: {e}")
            break

        studies = results.get("studies", [])
        successful_count = 0

        for study in studies:
            try:
                record = extract_trial_data(study)

                # Preserve the original search condition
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